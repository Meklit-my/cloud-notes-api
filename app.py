from flask import Flask, request, jsonify

#create a flask app instance
app = Flask(__name__)

notes = []
#define a route and a view function
@app.route("/")
def home():
    return "Cloud Notes API Running!"

@app.route("/notes", methods=["GET"])
def get_notes():
    return jsonify(notes)

@app.route("/notes", methods=["POST"])
def add_note():
    data = request.json
    notes.append(data["note"])
    return {"message": "Note added successfully"}

@app.route("/notes/<int:index>", methods=["DELETE"])
def delete_note(index):
    notes.pop(index)
    return {"message": "Deleted"}
#run the app if this file is executed
if __name__ == "__main__":
    app.run()