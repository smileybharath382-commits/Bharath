from flask import Flask, render_template, request

app = Flask(__name__)

# Simple recommendation logic
def recommend_outfit(occasion, budget, style):
    
    if occasion == "Wedding":
        if budget == "High":
            return "Designer Suit / Premium Lehenga with Accessories"
        else:
            return "Elegant Blazer with Formal Shoes"
    
    elif occasion == "Party":
        if style == "Casual":
            return "Trendy Jacket with Jeans and Sneakers"
        else:
            return "Slim Fit Shirt with Boots"
    
    elif occasion == "Office":
        return "Formal Shirt, Trousers and Leather Shoes"
    
    else:
        return "Smart Casual Outfit"

@app.route("/", methods=["GET", "POST"])
def home():
    recommendation = None
    
    if request.method == "POST":
        occasion = request.form["occasion"]
        budget = request.form["budget"]
        style = request.form["style"]
        
        recommendation = recommend_outfit(occasion, budget, style)
    
    return render_template("index.html", recommendation=recommendation)

if _name_ == "_main_":
    app.run(debug=True)f