async function generateTestCases() {
    const inputField = document.getElementById('featureInput');
    const generateBtn = document.getElementById('generateBtn');
    const loader = document.getElementById('loader');
    const btnText = document.getElementById('btnText');
    const resultSection = document.getElementById('resultSection');
    const outputContent = document.getElementById('outputContent');

    const description = inputField.value.trim();

    if (!description) {
        alert("Please enter a feature description first!");
        return;
    }

    // UI Loading State
    generateBtn.disabled = true;
    loader.classList.remove('hidden');
    resultSection.classList.remove('hidden');
    outputContent.innerHTML = "<p style='color: #94a3b8; font-style: italic;'>⚡ Awakening the Local LLM... (This may take 10-20s for the first run)</p>";

    try {
        const response = await fetch('/generate', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ feature_description: description })
        });

        if (!response.ok) {
            throw new Error(`Server Error: ${response.statusText}`);
        }

        // Streaming Logic
        const reader = response.body.getReader();
        const decoder = new TextDecoder();
        let accumulatedText = "";

        resultSection.classList.remove('hidden');
        outputContent.innerHTML = ""; // Clear previous output

        while (true) {
            const { done, value } = await reader.read();
            if (done) break;

            const chunk = decoder.decode(value, { stream: true });
            accumulatedText += chunk;

            // Real-time Markdown Rendering
            outputContent.innerHTML = marked.parse(accumulatedText);
        }

    } catch (error) {
        console.error("Transmission error:", error);
        alert("Error occurred: " + error.message);
    } finally {
        // Reset UI
        generateBtn.disabled = false;
        loader.classList.add('hidden');
        btnText.textContent = "Generate Test Cases";
    }
}
