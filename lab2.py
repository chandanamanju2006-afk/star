from flask import Flask,request,jsonify
import re
app=Flask(__name__)
def is_valid_email(email):
    pattern=r'^[Aa-Za-z0-9._%+-]+@[Aa-Za-z0-9._]+\.[Aa-Za-z]{2,}$'
    return re.match(pattern,email)
@app.route('/register',methods=['POST'])
def register():
    data=request.get_json()
    name=data.get("name")
    email=data.get("email")
    if not namae or not email:
        return jsonify({
            "status":"error",
            "message":"name and email are required"
        }),400
    if not is_valid_email(email):
        return jsonify({
            "status":"error",
            "message":"invalid email format"
        }),400
        return jsonify({
            "status":"success",
            "meaage":"student registerd successfully",
            "student":{
                "name":name,
                "email":email
            }
        }),201
if __name__=='__main__':
    app.run(debug=True, port=5003)