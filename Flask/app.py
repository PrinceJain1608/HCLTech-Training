from flask import Flask,render_template,redirect,url_for,request
app=Flask(__name__)
@app.route("/")
def home():
  return "<html><body><h1>Hello Its HTML Data</h1></body></html>"

@app.route("/project")
def project():
  return "This is the Project Page"

@app.route("/form",methods=["GET","POST"])
def form():
  if request.method=='POST':
    return redirect(url_for("result",marks=int(request.form["result"])))
  return render_template("index.html")

@app.route("/about")
def about():
  # return "Its Abou Page"
  # return redirect("/form")
  return redirect(url_for("form",name="Prince Jain"))

# @app.route("/success")
# def success():
#   return render_template("result.html",result="Success")

# @app.route("/fail")
# def fail():
#   return render_template("result.html",result="Retry")

@app.route("/result/<int:marks>")
def result(marks):
  # route=' '
  # if(marks>=50):
  #   route="/success"
  # else:
  #   route="/fail"
  return render_template("result.html",marks=int(marks))


if __name__=="__main__":
  app.run(debug=True)