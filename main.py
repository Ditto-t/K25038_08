from flask import Flask, request, render_template
from datetime import datetime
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


# 占いアプリの結果画面
@app.route("/uranai/play", methods=["POST"])
def uranai_play():

    # 名前を取得し、前後の空白を取り除く
    name = request.form.get("name", "").strip()

    # 生年月日を取得し、前後の空白を取り除く
    birthday = request.form.get("birthday", "").strip()

    # 占い結果の初期値
    uranai_rank = 1

    # 最初は正しい入力として扱う
    is_valid = True

    # 名前または生年月日が未入力の場合
    if not name or not birthday:
        is_valid = False

    else:
        try:
            # 入力された生年月日を日付に変換する
            birthday_date = datetime.strptime(
                birthday,
                "%Y-%m-%d"
            )

            # 今日の日付を取得する
            today = datetime.now()

            # 今日の日付をyyyyMMdd形式の整数にする
            today_int = int(
                today.strftime("%Y%m%d")
            )

            # 生年月日をyyyyMMdd形式の整数にする
            birth_int = int(
                birthday_date.strftime("%Y%m%d")
            )

            # 占い結果を取り出すためのリスト
            results_table = [5, 1, 3, 2, 4]

            # 今日の日付と生年月日の差の絶対値
            diff = abs(today_int - birth_int)

            # 差と名前の文字数を使って添字を計算する
            index = (diff * len(name)) % 5

            # 結果1から5を取得する
            uranai_rank = results_table[index]

        # 生年月日を正しい日付に変換できなかった場合
        except ValueError:
            is_valid = False

    # 入力不備の場合
    if not is_valid:
        uranai_rank = 1
        result_message = "入力不備で占えませんでした"

    # 正しく入力された場合
    else:
        result_messages = {
            1: "今日は慎重に行動すると良い日です。",
            2: "小さな幸運が見つかりそうです。",
            3: "落ち着いて行動すれば順調に進みます。",
            4: "新しいことに挑戦すると良い日です。",
            5: "とても良い運勢です。自信を持って行動しましょう。"
        }

        # 結果番号に対応したメッセージを取得する
        result_message = result_messages[uranai_rank]

    # 占い結果画面に値を渡す
    return render_template(
        "uranai_play.html",
        name=name,
        birthday=birthday,
        uranai_rank=uranai_rank,
        result_message=result_message,
        is_valid=is_valid
    )


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=8888,
        debug=True
    )