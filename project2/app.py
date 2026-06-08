from flask import Flask, render_template, request
import cipher
app = Flask(__name__)

@app.route('/')
def home():
  return render_template("index.html")

@app.route('/res.html', methods =['POST'])
def res():
  og = request.form['message']
  sh = int(request.form['shift'])
  e = cipher.encrypt(og, sh)
  d = cipher.decrypt(e, sh)
  return render_template('res.html', original = og, encrypted = e, decrypted = d)

if __name__ == "__main__":
  app.run(debug = True)