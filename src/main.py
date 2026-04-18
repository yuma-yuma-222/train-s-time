import json
from datetime import datetime
from fastapi import FastAPI, HTTPException, Request
# HTTPExceptionは、FastAPIでエラーを返すためのクラスです。
# これを使用して、クライアントにエラーメッセージと適切なHTTPステータスコードを返すことができます。
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory="templates")

JSON_FILE_PATH = "駅の時刻表.jsonをここに置いてください"

def read_json_file(file_path):
    with open(file_path, 'r') as file:
        data = json.load(file)
    return data

# def input_time():
#     time = input("次の予定は何時からですか？ (HH:MM): ")

#     try:
#         t = datetime.strptime(time, "%H:%M")
#         return time
#     except ValueError:
#         print("時間の形式が正しくありません。HH:MMの形式で入力してください。")
#         return input_time()


def calculate_moyori_time(time, read_data):
    input_time_obj = datetime.strptime(time, "%H:%M")

    for i, train in enumerate(read_data["trains"]):
        arrival_obj = datetime.strptime(train["arrival"], "%H:%M")

        if arrival_obj >= input_time_obj:
            if i == 0:
                return None, None, None

            prev_train = read_data["trains"][i-1]
            prev_arrival = datetime.strptime(prev_train["arrival"], "%H:%M")
            diff = input_time_obj - prev_arrival
            minutes = diff.seconds // 60
            return prev_train["departure"], minutes, prev_train["arrival"]
    return None, None, None




@app.get("/", response_class=HTMLResponse)
def from_page(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.on_event("startup")
def load_data():
    global timetable
    timetable = read_json_file(JSON_FILE_PATH)

@app.get("/moyori_time")
def get_moyori_time(time: str):
    try:
        datetime.strptime(time, "%H:%M")
    except ValueError:
        raise HTTPException(status_code=400, detail="時間の形式が正しくありません。HH:MMの形式で入力してください。")

    moyori_time, arrival_time, arrival = calculate_moyori_time(time, timetable)

    if moyori_time is None:
        raise HTTPException(status_code=404, detail="入力された時間に対して適切な電車が見つかりませんでした。")

    return {"result": f"オススメの電車は{arrival_time}分前の{arrival}に着く， {moyori_time} の電車です。"}
