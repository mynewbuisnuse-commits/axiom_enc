from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# ================= CIPHER TABLES =================

ENCRYPT_MAP = {
    'a':'2123','b':'3821uf','c':'3821dd','d':'3821ufdsad','e':'3821ufe',
    'f':'38ddd21uf','g':'99921uf','h':'2edddf','i':'-=das',
    'j':'dddddfjdsfkhas1uf','k':'3dd821uf','l':'ttuf','m':'3--d=1uf',
    'n':'3--d=ddddfsakoff','o':'3-532908f','p':'3--d50298f','q':'38d2dd3011uf',
    'r':'911','s':'3--d99f','t':'3--d=10000','u':'3--d=10090210',
    'v':'777','w':'3--d=100919111','x':'3--d=108181129011111',
    'y':'3--d=1rr','z':'3--d4739189ggdsf',
    '0':'d=0000','1':'d=1111','2':'d=2222','3':'d=3333','4':'d=4444',
    '5':'d=5555','6':'d=6666','7':'d=7777','8':'d=8888','9':'d=9999',
    # Arabic letters
    'ا':'ar=0001','أ':'ar=0001','إ':'ar=0001','آ':'ar=0001',
    'ب':'ar=0002',
    'ت':'ar=0003','ة':'ar=0003',
    'ث':'ar=0004','ج':'ar=0005','ح':'ar=0006','خ':'ar=0007','د':'ar=0008',
    'ذ':'ar=0009','ر':'ar=0010','ز':'ar=0011','س':'ar=0012','ش':'ar=0013',
    'ص':'ar=0014','ض':'ar=0015','ط':'ar=0016','ظ':'ar=0017','ع':'ar=0018',
    'غ':'ar=0019','ف':'ar=0020','ق':'ar=0021','ك':'ar=0022','ل':'ar=0023',
    'م':'ar=0024','ن':'ar=0025','ه':'ar=0026',
    'و':'ar=0027','ؤ':'ar=0027',
    'ي':'ar=0028','ى':'ar=0028','ئ':'ar=0028',
    ' ':'SP',
}

DECRYPT_MAP = {}
for _ch, _code in ENCRYPT_MAP.items():
    if _code not in DECRYPT_MAP:
        DECRYPT_MAP[_code] = _ch

SEPARATOR = ' | '


# ================= LOGIC =================

def encrypt_text(text):
    output = []
    for char in text:
        lower = char.lower()
        if lower in ENCRYPT_MAP:
            output.append(ENCRYPT_MAP[lower])
        elif char in ENCRYPT_MAP:
            output.append(ENCRYPT_MAP[char])
        else:
            output.append('?' + char + '?')
    return SEPARATOR.join(output)


def decrypt_text(text):
    tokens = [t.strip() for t in text.split(SEPARATOR.strip())]
    output = []
    for token in tokens:
        if token == '':
            continue
        if token in DECRYPT_MAP:
            output.append(DECRYPT_MAP[token])
        else:
            output.append('[?' + token + ']')
    return ''.join(output)


# ================= ROUTES =================

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/process', methods=['POST'])
def process():
    data = request.get_json()
    mode = data.get('mode', '')
    text = data.get('text', '')

    if not text:
        return jsonify({'error': 'No text provided'}), 400

    if mode == 'encrypt':
        result = encrypt_text(text)
    elif mode == 'decrypt':
        result = decrypt_text(text)
    else:
        return jsonify({'error': 'Invalid mode'}), 400

    return jsonify({'result': result})


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
