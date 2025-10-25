from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_URL = "https://api.data.gov.in/resource/35f01357-d25f-465f-8d6c-b98d9d719e09"
API_KEY = "YOUR_API_KEY"  # get it free from data.gov.in

@app.route('/')
def home():
    # You can restrict to one large state like Karnataka or Maharashtra
    districts = ["Bengaluru", "Mysuru", "Udupi", "Dakshina Kannada", "Tumakuru"]
    return render_template("index.html", districts=districts)

@app.route('/get_data', methods=['POST'])
def get_data():
    district = request.form['district']
    
    # Fetch data from API
    params = {
        "api-key": API_KEY,
        "format": "json",
        "filters[district]": district
    }
    
    response = requests.get(API_URL, params=params)
    data = response.json()

    if 'records' in data and data['records']:
        result = data['records'][0]
    else:
        result = {"message": "No data found for this district."}

    return render_template("result.html", district=district, result=result)

if __name__ == '__main__':
    app.run(debug=True)
