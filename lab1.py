from flask import Flask,jsonify
app=Flask(__name__)
users=[{"id":1,
        "name":"chand",
        "email":"chand@gmail.com",
        "age":23},
        {"id":2,
        "name":"danu",
        "email":"danu@gmail.com",
        "age":26},
        {"id":3,
        "name":"aanu",
        "email":"anu@gmail.com",
        "age":26}]
@app.route('/users',methods=['POST'])
def get_users():
    return jsonify({"success":True,
                    "message":"users retrieved successfully",
                    "count":len(users),
                    "data":users}),200
@app.route('/users/<int:id>',methods=['GET'])
def get_user(id):
    for user in users:
        if user["id"]==id:
            return jsonify({"success":True,
                            "message":"user retrieved successfully",
                            "data":user}),200
        return jsonify({"message":"user not found"}),400
if __name__=='__main__':
    app.run(debug=True)