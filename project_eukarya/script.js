script >
  async function identify() {
    const input = document
      .getElementById("dnaInput")
      .value.trim()
      .toUpperCase();
    const output = document.getElementById("output");

    try {
      const response = await fetch("/identify", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ sequence: input }),
      });

      if (response.ok) {
        const data = await response.json();
        output.textContent = `Species Name: ${data["Species Name"]}
Scientific Name: ${data["Scientific Name"]}
Local Name: ${data["Local Name"]}
DNA Sequence: ${data["DNA Seq"]}
Evolution History: ${data["Evolution History"]}
Special Feature: ${data["Special Feature"]}`;
      } else {
        const err = await response.json();
        output.textContent = err.error || "No match found.";
      }
    } catch (err) {
      output.textContent = "⚠️ Error connecting to backend.";
    }
  };

function searchByFile() {
  document.getElementById("output").textContent =
    "📂 File search not yet implemented.";
}
