from flask import Flask, render_template, request

app = Flask(__name__)

# Ini adalah 'Database' sederhana kita
# Formatnya: 'nomor_resi': 'status_barang'
data_resi = {
    '123': 'Barang sedang di gudang Jakarta',
    '456': 'Barang sedang dikirim ke tujuan',
    '789': 'Barang sudah sampai!'
}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/resi')
def resi():
    return render_template('resi.html')

@app.route('/hasil', methods=['POST'])
def hasil():
    nomor = request.form['nomor_resi']
    # Mencari status berdasarkan nomor yang diketik
    status = data_resi.get(nomor, "Resi tidak ditemukan! Coba lagi.")
    
    return f"""
    <html>
    <body style="font-family: sans-serif; text-align: center; padding-top: 50px;">
        <h1>Hasil Pencarian</h1>
        <p>Nomor Resi: <b>{nomor}</b></p>
        <p>Status: <b>{status}</b></p>
        <a href='/resi'>Kembali</a>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(debug=True)