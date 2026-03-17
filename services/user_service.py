from flask import redirect, request, session
from flask_restful import Resource
import sqlite3
from .encryption_service import EncryptionService
from .hash_service import HashService
import base64

DB = 'expenses.db'

hashService = HashService()
encryptionService = EncryptionService()

class UserRegister(Resource):
    def post(self):
        data = request.get_json()
        username = data['username']
        name = data['name']
        nonce, ciphertext, tag = encryptionService.encrypt(name)
        name_enc = base64.b64encode(nonce + ciphertext + tag).decode('utf-8')
        password_hash = hashService.hash_password(data['password'])

        conn = sqlite3.connect(DB)
        try:
            conn.execute(
                'INSERT INTO users (username, name, password_hash) VALUES (?, ?, ?)',
                (username, name_enc, password_hash,)
            )
            conn.commit()
        except sqlite3.IntegrityError:
            conn.close()
            return {'message':'Username already exists'}, 400

        conn.close()
        return {'message':'User created successfully'}, 201
    
class UserLogin(Resource):
    def post(self):
        data = request.get_json()
        conn = sqlite3.connect(DB)
        try:
            cursor = conn.execute('''
                                SELECT username, name, password_hash FROM users
                                    WHERE username = ?
                                ''', (data['username'],)
                                )                
        except sqlite3.IntegrityError:     
            conn.close()
            return {'message':'Integrity error'}, 400      
        
        username = None
         
        for row in cursor.fetchall():

            print(row)
            username = row[0]
            name = row[1]
            password_hash = row[2]

        conn.close()

        if not username or not hashService.verify_password(data['password'], password_hash):
            return {'message':'Invalid username or password'}, 401
        
        data_bytes = base64.b64decode(name)
        nonce = data_bytes[:15]
        ciphertext = data_bytes[15:-16]
        tag = data_bytes[-16:]
        name_dec = encryptionService.decrypt(nonce, ciphertext, tag)
        print(f'Welcome {name_dec}!')

        session['username'] = username
        return {'message':'Login successful'}, 200