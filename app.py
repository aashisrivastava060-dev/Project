from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():

    if request.method == 'POST':

        source = request.form['source']
        destination = request.form['destination']

        # AI Safety Logic
        danger_places = ["delhi", "dark area", "isolated road"]

        if destination.lower() in danger_places:
            safety = "Unsafe Route ❌"
            score = "45%"
            crime = "High Crime Area 🚨"
        else:
            safety = "Safe Route ✅"
            score = "90%"
            crime = "Low Crime Area ✅"

        # Weather
        weather = "Cloudy ☁️"

        # Traffic
        traffic = "Heavy Traffic 🚗"

        # Google Maps
        map_url = f"https://www.google.com/maps/dir/{source}/{destination}"

        # Nearby Police Station
        police_url = f"https://www.google.com/maps/search/police+station+near+{destination}"

        # AI Chatbot
        ai_tip = "Avoid isolated roads at night and share your live location."

        return render_template(
            'result.html',
            source=source,
            destination=destination,
            safety=safety,
            score=score,
            crime=crime,
            weather=weather,
            traffic=traffic,
            map_url=map_url,
            police_url=police_url,
            ai_tip=ai_tip
        )

    return render_template('index.html')


if __name__ == '__main__':
    app.run(debug=True)