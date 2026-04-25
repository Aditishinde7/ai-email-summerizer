async function summarize() {
    const content = document.getElementById("emailInput").value;
    const length = document.getElementById("length").value;

    document.getElementById("loader").classList.remove("hidden");

   const response = await fetch("http://127.0.0.1:8000/summarize", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ content, length })
    });

    const data = await response.json();

    document.getElementById("loader").classList.add("hidden");

    document.getElementById("result").innerText =
        "AI Output:\n" + data.ai_output +
        "\n\nPriority: " + data.priority +
        "\n\nTasks:\n" + data.tasks.join("\n") +
        "\n\nEntities:\n" + JSON.stringify(data.entities, null, 2);
}

document.getElementById("fileInput").addEventListener("change", async function () {
    const file = this.files[0];
    const formData = new FormData();
    formData.append("file", file);

    const res = await fetch("http://127.0.0.1:8000/upload", {
        method: "POST",
        body: formData
    });
    function toggleTheme() {
    document.body.classList.toggle("dark");
}

    const data = await res.json();
    document.getElementById("emailInput").value = data.content;
});