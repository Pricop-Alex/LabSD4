import sqlite3
from flask import request, session
from flask_restful import Resource

DB = 'expenses.db'

class ExpenseService(Resource):
    def post(self):
        if 'username' not in session:
            return {'message': 'Not authenticated'}, 401

        data = request.get_json()
        username = session['username']

        conn = sqlite3.connect(DB)
        try:
            # Get user_id from username
            cursor = conn.execute('SELECT id FROM users WHERE username = ?', (username,))
            user_row = cursor.fetchone()
            if not user_row:
                conn.close()
                return {'message': 'User not found'}, 404

            user_id = user_row[0]

            conn.execute(
                'INSERT INTO expenses (user_id, category, amount, date) VALUES (?, ?, ?, ?)',
                (user_id, data['category'], data['amount'], data['date'])
            )
            conn.commit()
            conn.close()
            return {'message': 'Expense added successfully'}, 201
        except Exception as e:
            conn.close()
            return {'message': f'Error adding expense: {str(e)}'}, 500

    def get(self):
        if 'username' not in session:
            return {'message': 'Not authenticated'}, 401

        username = session['username']
        conn = sqlite3.connect(DB)

        try:
            # Get user_id from username
            cursor = conn.execute('SELECT id FROM users WHERE username = ?', (username,))
            user_row = cursor.fetchone()
            if not user_row:
                conn.close()
                return {'message': 'User not found'}, 404

            user_id = user_row[0]

            cursor = conn.execute(
                'SELECT category, amount, date FROM expenses WHERE user_id = ? ORDER BY date DESC',
                (user_id,)
            )

            expenses = []
            for row in cursor.fetchall():
                expenses.append({
                    'category': row[0],
                    'amount': row[1],
                    'date': row[2]
                })

            conn.close()
            return {'expenses': expenses}, 200
        except Exception as e:
            conn.close()
            return {'message': f'Error retrieving expenses: {str(e)}'}, 500

    def get(self):
        conn = sqlite3.connect(DB)
        cursor = conn.cursor()

        username = session.get('username')
        cursor.execute('''
            SELECT e.id, e.category, e.amount, e.date FROM expenses e
            JOIN users u ON e.user_id = u.id
            WHERE u.username = ?
        ''', (username,))

        expenses = [
            {
                'id': row[0],
                'category': row[1], 
                'amount': row[2], 
                'date': row[3]
            }
            for row in cursor.fetchall()
        ]
        return {'expenses': expenses}, 200