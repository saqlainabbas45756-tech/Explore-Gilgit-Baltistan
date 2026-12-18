from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-secret-key-before-deployment"

DESTINATIONS = [
    {
        "name": "Hunza Valley", "region": "Hunza", "tag": "Valleys",
        "description": "A mountain valley known for its dramatic peaks, welcoming communities and historic forts.",
        "image": "https://images.unsplash.com/photo-1590756254933-2873d72a83b5?auto=format&fit=crop&w=1200&q=85"
    },
    {
        "name": "Skardu", "region": "Baltistan", "tag": "Lakes & mountains",
        "description": "A gateway to high mountains, clear lakes, wide valleys and the cultural heart of Baltistan.",
        "image": "https://images.unsplash.com/photo-1566837497312-7be4f6c6f4d3?auto=format&fit=crop&w=1200&q=85"
    },
    {
        "name": "Deosai National Park", "region": "Baltistan", "tag": "High plateau",
        "description": "A vast high-altitude plateau with open landscapes, seasonal flowers and rich wildlife.",
        "image": "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?auto=format&fit=crop&w=1200&q=85"
    },
    {
        "name": "Khunjerab Pass", "region": "Upper Hunza", "tag": "Mountain pass",
        "description": "A spectacular high mountain pass on the Pakistan–China border.",
        "image": "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?auto=format&fit=crop&w=1200&q=85"
    },
    {
        "name": "Fairy Meadows", "region": "Diamer", "tag": "Mountain views",
        "description": "A celebrated meadow offering unforgettable views of Nanga Parbat.",
        "image": "https://images.unsplash.com/photo-1470770841072-f978cf4d019e?auto=format&fit=crop&w=1200&q=85"
    },
    {
        "name": "Shigar Fort", "region": "Shigar", "tag": "Heritage",
        "description": "A restored historic fort that shares stories of the region's architecture and past.",
        "image": "https://images.unsplash.com/photo-1518005020951-eccb494ad742?auto=format&fit=crop&w=1200&q=85"
    }
]

PAGES = {
    "culture": {
        "eyebrow": "PEOPLE & HERITAGE",
        "title": "A culture shaped by mountains",
        "intro": "Gilgit-Baltistan is home to diverse communities, languages, crafts, music and traditions. Each valley has its own identity, while hospitality is a value shared across the region.",
        "sections": [
            ("Languages", "Communities speak several languages, including Shina, Balti, Burushaski, Wakhi, Khowar and Urdu. Language and oral storytelling help preserve local identity."),
            ("Traditional clothing", "Traditional clothing varies between communities and seasons. Woollen fabrics, caps and locally made garments reflect both practical mountain life and regional style."),
            ("Music and crafts", "Folk music, instruments, woodwork, weaving and embroidery are important parts of cultural expression. Local artisans continue skills passed between generations."),
            ("Hospitality", "Guests are often welcomed with warmth and generous food. Sharing tea and a meal is an important part of social life in many communities.")
        ]
    },
    "history": {
        "eyebrow": "PAST & PRESENT",
        "title": "Stories written across the valleys",
        "intro": "The history of Gilgit-Baltistan reflects centuries of trade, local kingdoms, cultural exchange and life along important mountain routes.",
        "sections": [
            ("Ancient connections", "The region formed part of historic networks linking Central and South Asia. Mountain passes connected communities, traders and travellers across difficult terrain."),
            ("Kingdoms and forts", "Local principalities and ruling families shaped the history of areas such as Hunza, Nagar, Skardu and Shigar. Forts and old settlements remain visible reminders of these periods."),
            ("Silk Route heritage", "Routes through the mountains connected merchants and travellers. These exchanges influenced languages, crafts, beliefs and architecture."),
            ("A living heritage", "Historic places are not only monuments: they are part of the living memory of local communities. Responsible preservation helps future generations understand them.")
        ]
    },
    "foods": {
        "eyebrow": "TASTE THE REGION",
        "title": "Traditional flavours of the north",
        "intro": "Food in Gilgit-Baltistan reflects the climate, agriculture and traditions of its communities. Recipes differ from valley to valley and from family to family.",
        "sections": [
            ("Mamtu", "Steamed dumplings commonly associated with Baltistan, often filled with seasoned meat and served hot."),
            ("Chapshuro", "A savoury stuffed bread associated with Hunza and nearby areas, usually filled with seasoned minced meat."),
            ("Harissa", "A slow-cooked, hearty dish made in different regional styles, often enjoyed during colder weather and special occasions."),
            ("Marzan", "A traditional buckwheat-based food in Baltistan, often served with local accompaniments."),
            ("Apricots and local produce", "Apricots, walnuts, cherries, apples and other local produce are important to regional food culture and household life.")
        ]
    },
    "festivals": {
        "eyebrow": "CELEBRATIONS & COMMUNITY",
        "title": "Traditions that bring people together",
        "intro": "Seasonal celebrations, community gatherings, sports and music help keep local traditions alive. Customs and festival dates can vary by valley and year.",
        "sections": [
            ("Nowruz", "Observed by some communities, Nowruz marks the arrival of spring and is associated with renewal, family gatherings and cultural traditions."),
            ("Harvest celebrations", "Seasonal events can celebrate the harvest and the agricultural calendar, bringing neighbours and families together."),
            ("Traditional sports", "Polo has a strong heritage in parts of the region. Other local games and community competitions are also part of social life."),
            ("Music and dance", "Traditional music and dance are shared at weddings, festivals and gatherings, with styles varying across communities.")
        ]
    }
}

@app.route("/")
def home():
    return render_template("index.html", destinations=DESTINATIONS)

@app.route("/<page>")
def information_page(page):
    if page not in PAGES:
        return render_template("404.html"), 404
    return render_template("info.html", page=PAGES[page], page_key=page)

@app.route("/places")
def places():
    return render_template("places.html", destinations=DESTINATIONS)

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()

        if not name or not email or not message:
            flash("Please complete every field before sending.", "error")
        elif len(message) < 10:
            flash("Please write a little more in your message (at least 10 characters).", "error")
        else:
            # This starter version validates the form but does not email or save messages.
            flash("Thanks for your message! The demo form is working.", "success")
            return redirect(url_for("contact"))

    return render_template("contact.html")

if __name__ == "__main__":
    app.run(debug=True)
