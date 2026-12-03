from flask import Flask, request, render_template
import random


app = Flask(__name__)


# トップページ
@app.route("/")
def index():
    return render_template("index.html")


# じゃんけんアプリの入力画面
@app.route("/janken")
def janken():
    return render_template("janken_form.html")


# じゃんけんアプリの結果画面
@app.route("/janken/play", methods=["POST"])
def janken_play():

    # 名前を取得する
    name = request.form.get("name", "").strip()

    # 名前が未入力の場合
    if not name:
        name = "名無しさん"

    # プレイヤーの手を取得する
    hand = request.form.get("hand")

    # 接待モードの状態を取得する
    is_settai = bool(request.form.get("is_settai"))

    # 接待モードの場合
    if is_settai:

        # 手が未選択の場合はグーとして扱う
        if hand is None:
            hand = "rock"

        # CPUが必ず負ける手を出す
        if hand == "rock":
            cpu = "scissor"

        elif hand == "scissor":
            cpu = "paper"

        else:
            cpu = "rock"

    # 通常モードの場合
    else:
        cpu = random.choice(
            ["rock", "scissor", "paper"]
        )

    # 最初はプレイヤーが勝っていない状態
    is_win = False

    # じゃんけんの勝敗判定
    if hand == cpu:
        result_message = "あいこ"

    elif hand == "rock":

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

    # じゃんけん結果画面に値を渡す
    return render_template(
        "janken_play.html",
        result_message=result_message,
        name=name,
        hand=hand,
        cpu=cpu,
        is_win=is_win
    )


# 占いアプリの入力画面
@app.route("/uranai")
def uranai():
    return render_template("uranai_form.html")


# 占いアプリの仮の結果画面
@app.route("/uranai/play", methods=["POST"])
def uranai_play():

    # 入力フォームから名前と生年月日を取得する
    name = request.form.get("name")
    birthday = request.form.get("birthday")

    # 1回目では、占い計算はまだ実装しない
    result_message = "占い結果は次の段階で実装します。"

    # 占い結果画面に値を渡す
    return render_template(
        "uranai_play.html",
        name=name,
        birthday=birthday,
        result_message=result_message
    )


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=8888,
        debug=True
    )