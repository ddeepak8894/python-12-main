# REST services

from flask import Flask, request


depts = [
    {"deptno": 10, "dname": "ACCOUNTING", "loc": "NEW YORK"},
    {"deptno": 20, "dname": "RESEARCH", "loc": "WASHINGTON"},
    {"deptno": 30, "dname": "SALES", "loc": "DALLAS"},
    {"deptno": 40, "dname": "OPERATIONS", "loc": "FLORIDA"}
]
app = Flask(__name__)


@app.get("/dept")
# @app.route("/dept") # default: methods=["GET"]
def find_all_dept():
    return depts


@app.get("/dept/<int:id>")
# @app.route("/dept/<int:id>", methods=["GET"])
def find_dept_by_id(id):
    found = [d for d in depts if d["deptno"] == id]
    if len(found) > 0:
        return found[0]
    else:
        return {"message": "Dept Not Found"}


@app.post("/dept")
# @app.route("/dept", methods=["POST"])
def save_dept():
    newdept = request.get_json()
    depts.append(newdept)
    return {"message": "Dept Added"}


@app.put("/dept/<int:id>")
# @app.route("/dept/<int:id>", methods=["PUT"])
def update_dept(id):
    found = [d for d in depts if d["deptno"] == id]
    if len(found) > 0:
        dept = found[0]
        moddept = request.get_json()
        dept["dname"] = moddept["dname"]
        dept["loc"] = moddept["loc"]
        return {"message": "Dept Updated"}
    else:
        return {"message": "Dept Not Found"}


@app.delete("/dept/<int:id>")
# @app.route("/dept/<int:id>", methods=["DELETE"])
def delete_dept_by_id(id):
    found = [d for d in depts if d["deptno"] == id]
    if len(found) > 0:
        depts.remove(found[0])
        return {"message": "Dept Deleted"}
    else:
        return {"message": "Dept Not Found"}


if __name__ == '__main__':
    app.run(debug=True)

