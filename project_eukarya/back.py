from flask import Flask, request, jsonify, render_template
import random

app = Flask(__name__)

# Function to generate random 5-letter DNA sequence
def random_dna():
    return ''.join(random.choices("ATCG", k=5))

# Your organisms list here (copy the same organisms + loop for 100 random ones)
organisms = [
    {"Species Name":"Clownfish","Scientific Name":"Amphiprion ocellaris","Local Name":"Nemo","DNA Seq":"ATGCC","Evolution History":"Reef fish, symbiosis with anemones","Special Feature":"Bright colors, immunity to anemone sting"},
    {"Species Name":"Blue Whale","Scientific Name":"Balaenoptera musculus","Local Name":"Whale","DNA Seq":"GGTAC","Evolution History":"Evolved from land mammals","Special Feature":"Largest animal, long-distance migration"},
    {"Species Name":"Great White Shark","Scientific Name":"Carcharodon carcharias","Local Name":"Shark","DNA Seq":"TCGAA","Evolution History":"Ancient predatory fish","Special Feature":"Acute sense of smell, apex predator"},
    {"Species Name":"Giant Squid","Scientific Name":"Architeuthis dux","Local Name":"Deep squid","DNA Seq":"CACGT","Evolution History":"Deep-sea cephalopod evolution","Special Feature":"Huge size, deep-sea hunting"},
    {"Species Name":"Seahorse","Scientific Name":"Hippocampus kuda","Local Name":"Kuda","DNA Seq":"AGTCC","Evolution History":"Evolved for upright swimming","Special Feature":"Male pregnancy, camouflaging tail"},
    {"Species Name":"Electric Eel","Scientific Name":"Electrophorus electricus","Local Name":"Eel","DNA Seq":"CTGTA","Evolution History":"Freshwater predatory fish","Special Feature":"Can generate electricity"},
    {"Species Name":"Manta Ray","Scientific Name":"Manta birostris","Local Name":"Ray","DNA Seq":"GACCT","Evolution History":"Cartilaginous fish evolution","Special Feature":"Huge wingspan, filter-feeder"},
    {"Species Name":"Octopus","Scientific Name":"Octopus vulgaris","Local Name":"Common octopus","DNA Seq":"TATGC","Evolution History":"Highly intelligent mollusk","Special Feature":"Camou˚flage, problem-solving skills"},
    {"Species Name":"Coral","Scientific Name":"Acropora millepora","Local Name":"Coral","DNA Seq":"AGGTA","Evolution History":"Colonial cnidarian","Special Feature":"Reef building, symbiosis with algae"},
    {"Species Name":"Starfish","Scientific Name":"Asterias rubens","Local Name":"Sea star","DNA Seq":"CCGAT","Evolution History":"Echinoderm evolution","Special Feature":"Can regenerate limbs"}
]

# Add your random 100 organisms here (same loop as before)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/identify", methods=["POST"])
def identify():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No JSON data provided"}), 400
    dna_seq = data.get("sequence", "").upper()
    for org in organisms:
        if org["DNA Seq"].upper() == dna_seq:
            return jsonify(org)
    return jsonify({"error": "No organism found with that DNA sequence."}), 404

if __name__ == "__main__":
    app.run(debug=True)