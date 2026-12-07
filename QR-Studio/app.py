from flask import Flask, render_template, request
import qrcode

app = Flask(__name__)
project = 'QR Studio'

@app.route('/')
def home():
    return render_template('index.html', project='QR Studio')

@app.route('/generate', methods=['POST'])
def generate_qr():
    data = request.form['data']

    qr = qrcode.QRCode()
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image()
    img.save('static/qr_codes/qr.png')

    return render_template(
        'index.html',
        qr_code='qr_codes/qr.png',
        project='QR Studio'
    )

if __name__ == '__main__':
    app.run(debug=True, port=5001)