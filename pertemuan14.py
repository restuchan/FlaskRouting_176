from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route("/hasil", methods=["POST"]) 
def hasil():
    input_nama = request.form.get("nama_user") 
    
    if not input_nama:
        return "Woi masukkin nama dulu! (Klik back untuk kembali)"
        
    return render_template("hasil.html", nama_user=input_nama) 

if __name__ == '__main__':
    app.run(debug=True)