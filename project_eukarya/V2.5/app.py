# --- 1. IMPORT NECESSARY LIBRARIES ---
# Flask is used to create the web server.
# jsonify is used to send data back to the front-end in a web-friendly format.
# CORS (Cross-Origin Resource Sharing) is needed to allow your front-end (even if opened as a local file) to talk to this backend.
from flask import Flask, jsonify, request
from flask_cors import CORS
import random

# --- 2. INITIALIZE THE FLASK APP ---
app = Flask(__name__)
CORS(app) # This enables communication between the front-end and backend

# --- 3. ORGANISM DATABASE ---
# This is the same data and randomization logic from your tkinter script.
def random_dna():
    return ''.join(random.choices("ATCG", k=5))

organisms = [
    {"Species Name":"Clownfish","Scientific Name":"Amphiprion ocellaris","Local Name":"Nemo","DNA Seq":"ATGCC","Evolution History":"Reef fish, symbiosis with anemones","Special Feature":"Bright colors, immunity to anemone sting"},
    {"Species Name":"Blue Whale","Scientific Name":"Balaenoptera musculus","Local Name":"Whale","DNA Seq":"GGTAC","Evolution History":"Evolved from land mammals","Special Feature":"Largest animal, long-distance migration"},
    {"Species Name":"Great White Shark","Scientific Name":"Carcharodon carcharias","Local Name":"Shark","DNA Seq":"TCGAA","Evolution History":"Ancient predatory fish","Special Feature":"Acute sense of smell, apex predator"},
    {"Species Name":"Giant Squid","Scientific Name":"Architeuthis dux","Local Name":"Deep squid","DNA Seq":"CACGT","Evolution History":"Deep-sea cephalopod evolution","Special Feature":"Huge size, deep-sea hunting"},
    {"Species Name":"Seahorse","Scientific Name":"Hippocampus kuda","Local Name":"Kuda","DNA Seq":"AGTCC","Evolution History":"Evolved for upright swimming","Special Feature":"Male pregnancy, camouflaging tail"},
    {"Species Name":"Electric Eel","Scientific Name":"Electrophorus electricus","Local Name":"Eel","DNA Seq":"CTGTA","Evolution History":"Freshwater predatory fish","Special Feature":"Can generate electricity"},
    {"Species Name":"Manta Ray","Scientific Name":"Manta birostris","Local Name":"Ray","DNA Seq":"GACCT","Evolution History":"Cartilaginous fish evolution","Special Feature":"Huge wingspan, filter-feeder"},
    {"Species Name":"Octopus","Scientific Name":"Octopus vulgaris","Local Name":"Common octopus","DNA Seq":"TATGC","Evolution History":"Highly intelligent mollusk","Special Feature":"Camouflage, problem-solving skills"},
    {"Species Name":"Coral","Scientific Name":"Acropora millepora","Local Name":"Coral","DNA Seq":"AGGTA","Evolution History":"Colonial cnidarian","Special Feature":"Reef building, symbiosis with algae"},
    {"Species Name":"Starfish","Scientific Name":"Asterias rubens","Local Name":"Sea star","DNA Seq":"CCGAT","Evolution History":"Echinoderm evolution","Special Feature":"Can regenerate limbs"}
]

# Generate 100 more random organisms
features = ["Mammal", "Fish", "Mollusk", "Coral", "Crustacean", "Echinoderm", "Shark", "Ray", "Cephalopod", "Jellyfish"]
prefix = ["Atlantic","Pacific","Giant","Tiny","Striped","Blue","Deep","Golden","Silver","Red"]
types = ["Dolphin","Tuna","Lobster","Shrimp","Squid","Octopus","Clam","Whale","Ray","Crab"]

for i in range(100):
    sp_name = f"{random.choice(prefix)} {random.choice(types)}"
    # Ensure generated DNA sequence is unique
    new_dna = random_dna()
    while any(org['DNA Seq'] == new_dna for org in organisms):
        new_dna = random_dna()

    organisms.append({
        "Species Name": sp_name,
        "Scientific Name": sp_name.replace(" ","_").lower(),
        "Local Name": sp_name.split()[1],
        "DNA Seq": new_dna,
        "Evolution History": f"Evolutionary line of {sp_name.split()[1]}",
        "Special Feature": random.choice(features)
    })

# --- 4. CREATE THE API ENDPOINT ---
# This is the URL that the front-end will send its requests to.
# For example: http://127.0.0.1:5000/identify
@app.route("/identify", methods=["POST"])
def identify_species():
    """
    This function handles the search request from the front-end.
    """
    # Get the DNA sequence sent from the front-end
    data = request.get_json()
    dna_input = data.get("sequence", "").upper()

    # Basic validation
    if not dna_input or len(dna_input) != 5:
        # Return an error message with a 400 status code (Bad Request)
        return jsonify({"error": "Please provide a valid 5-letter DNA sequence."}), 400

    # Search for the organism in the list
    found_organism = None
    for org in organisms:
        if org["DNA Seq"].upper() == dna_input:
            found_organism = org
            break

    # Send back the result
    if found_organism:
        return jsonify(found_organism)
    else:
        # Return a "not found" error with a 404 status code
        return jsonify({"error": "No organism found with this DNA sequence."}), 404

# --- 5. RUN THE SERVER ---
# This makes the server start listening for requests when you run the script.
if __name__ == "__main__":
    # The debug=True flag allows for easier development.
    # The server will run on http://127.0.0.1:5000 by default.
    app.run(debug=True)

