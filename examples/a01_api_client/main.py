import requests
import pandas as pd

def get_json_from_api(url: str) -> list[dict]:
    """
    指定されたURLからJSONデータを取得する
    """
    response = requests.get(url)
    response.raise_for_status()  # エラーがあれば例外を発生させる
    return response.json()

def save_to_csv(data: list[dict], filename: str) -> None:
    """
    JSONデータをCSVファイルに出力する
    """
    df = pd.DataFrame(data)
    df.to_csv(filename, index=False)

if __name__ == '__main__':
    API_URL = "https://jsonplaceholder.typicode.com/users"
    OUTPUT_CSV = "users.csv"
    
    try:
        user_data = get_json_from_api(API_URL)
        save_to_csv(user_data, OUTPUT_CSV)
        print(f"Successfully saved data to {OUTPUT_CSV}")
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")