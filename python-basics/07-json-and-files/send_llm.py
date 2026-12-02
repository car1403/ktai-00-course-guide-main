import json

def send_llm(json_text:str):
    result = dict()
    result["response"] = "오늘 날씨 좋다"
    result["token"] = 10.2
    json_result = json.dumps(result, ensure_ascii=False)
    # JSON
    return json_result

def request(text:str):
    text_dict = dict()
    text_dict["question"] = text
    text_dict["quarter"] = 100
    text_dict["system"] = "친절한 선생님처럼 이야기해줘"

    json_text = json.dumps(text_dict, ensure_ascii=False)
    response = send_llm(json_text)
    return response




def app():
    """ 이 프로그램은 JSON TEST 입니다. """
    while(True):
        cmd = input("질문을 입력 하세요:(q)")
        if cmd == "q":
            print('bye')
            break
        else:
            print(f"당신의 질문은: {cmd}")
            json_result = request(cmd)
            dict_result = json.loads(json_result)
            print(f"LLM 답변: {dict_result['response']} ")

if __name__=="__main__":
    app()
