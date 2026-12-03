from flask import Flask, request, render_template
import random  # ランダムデータ作成のためのライブラリ


app = Flask(__name__)


# 1. プロジェクトのトップ
@app.route("/")
def index():
    return render_template("index.html")


# 2. じゃんけんアプリの入力フォーム
@app.route("/janken")
def janken():
    # じゃんけんの入力画面のテンプレートを呼び出す
    return render_template("janken_form.html")


# 3. じゃんけんデータ送信先とじゃんけん結果表示画面
@app.route("/janken/play", methods=["POST"])
def janken_play():

    # 名前をフォームから取得する
    name = request.form.get("name")

    # 名前が未入力の場合
    if not name:
        name = "名無しさん"

    # プレイヤーの手を取得する
    hand = request.form.get("hand", None)

    # 接待モードのチェック状態を取得する
    is_settai = bool(request.form.get("is_settai"))

    # 接待モードの場合
    if is_settai:

        # プレイヤーの手が未選択ならグーとして扱う
        if hand is None:
            hand = "rock"

        # CPUが必ず負ける手を設定する
        if hand == "rock":
            cpu = "scissor"

        elif hand == "scissor":
            cpu = "paper"

        elif hand == "paper":
            cpu = "rock"

    # 通常モードの場合
    else:
        # CPUの手をランダムに選ぶ
        cpu = random.choice(["rock", "scissor", "paper"])

    # 最初は勝利していない状態にする
    is_win = False

    # じゃんけん処理
    if hand == cpu:
        result_message = "あいこ"

    else:
        if hand == "rock":
            if cpu == "scissor":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)

        elif hand == "scissor":
            if cpu == "paper":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)

        elif hand == "paper":
            if cpu == "rock":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)

        else:
            result_message = "後出しはダメです。"

    # 結果表示用のテンプレートにデータを渡す
    return render_template(
        "janken_play.html",
        result_message=result_message,
        name=name,
        hand=hand,
        cpu=cpu,
        is_win=is_win
    )


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=8888,
        debug=True
    )