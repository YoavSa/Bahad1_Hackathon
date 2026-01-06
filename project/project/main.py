from flask import Flask, render_template, request, redirect, url_for
from database.Users import Users
app = Flask(__name__)
users = Users()

@app.route('/')
@app.route('/page/<page_name>')
def get_page(page_name=None):
    args = list(request.args)
    if page_name and page_name != 'signup' and 'user' not in args:
        return redirect("/")
    return render_template(
        f"{page_name or 'login'}.html",
        permissions={
            "courses": True,
            "personal": False,
            "users": True,
            "upload": True
        }
    )

@app.route("/page/signup", methods=["POST"])
def signup():
    username = request.form["username"]
    password = request.form["password"]
    user = users.add_user(user_id=username, password=password, name='', battalion='', team='')
    return redirect(f"/page/home?user={user.get_user_identifier()}")

@app.route("/", methods=["POST"])
@app.route("/page/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]
    user = users.get_users_by(lambda user: user.id == username and user.check_password(password))
    if not user:
        return redirect("/")
    return redirect(f"/page/home?user={user[0].get_user_identifier()}")

if __name__ == '__main__':
    app.run(debug=True, port=1111)
