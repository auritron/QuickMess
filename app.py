import json
<<<<<<< HEAD
from flask import Flask, render_template

app = Flask(__name__)

def extract_menu(data):
    days = []
    for date, day_data in data["menu"].items():
        meals = []
        for meal_name, meal in day_data["meals"].items():
            items = []
            for item in meal["items"]:
                name = item["name"] if isinstance(item, dict) else item
                tags = item.get("tags", []) if isinstance(item, dict) else []
                items.append({"name": name, "tags": tags})
            meals.append({
                "meal_name": meal_name,
                "display_name": meal["name"],
                "start_time": meal["startTime"],
                "end_time": meal["endTime"],
                "items": items,
            })
        days.append({"date": date, "day_name": day_data["day"], "meals": meals})

    days.sort(key=lambda d: d["date"])
    return days
=======
import requests
from flask import Flask, render_template ,request

app = Flask(__name__)

api_base = "https://tikm.coolstuff.work/api/"

def get_menu(endpoint):
    
    params = {"v":"1","week":"","weekStart":"","date":""}
    
    try: 
        r = requests.get(api_base+endpoint,params=params,timeout=5)
        if(r.status_code==200):
            data = r.json()
            return data
        else: 
            return None
    except:
        return None
>>>>>>> 5fb5a46 (site updated)


@app.route("/")
def home():
<<<<<<< HEAD
    with open("menu.json") as f:
        data = json.load(f)

    days = extract_menu(data)
    return render_template("index.html", days=days)

=======
    #In case view does not show in the link, it assigns the default value normal to it
    #request is not a requests library tool
    current_view = request.args.get("view","normal")

    normal_data = get_menu("menu")
    jain_data = get_menu("jain-menu")
    week_title = "Week-Menu"
    if normal_data and "week" in normal_data:
      week_title = normal_data["week"]
    elif jain_data and "week" in jain_data:
      week_title = jain_data["week"]
    
    print(current_view)
    return render_template('index.html',normal=normal_data,jain=jain_data,week_title=week_title,current_view=current_view)
>>>>>>> 5fb5a46 (site updated)

if __name__ == "__main__":
    app.run(debug=True)