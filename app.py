from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html', error=None)

@app.route('/calc', methods=['POST'])
def calc():
    num1 = request.form.get('num1')
    num2 = request.form.get('num2')
    
    # ① 空欄チェック
    if not num1 or not num2:
        return render_template('index.html', error="両方の数字を入力してください")
    
    # ② 数値変換チェック
    try:
        num1 = float(num1)
        num2 = float(num2)
    except ValueError:
        return render_template('index.html', error="数字を入力してください")
    
    # ③ ゼロ割りチェック
    if num2 == 0:
        return render_template('index.html', error="0で割ることはできません")
    
    # 計算
    result_add = num1 + num2
    result_sub = num1 - num2
    result_mul = num1 * num2
    result_div = num1 / num2
    
    return render_template('result.html',
        num1=num1, num2=num2,
        result_add=result_add,
        result_sub=result_sub,
        result_mul=result_mul,
        result_div=result_div
    )

if __name__ == '__main__':
    app.run(debug=True)