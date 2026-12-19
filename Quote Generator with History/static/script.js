
const generateBtn = document.getElementById("generate-btn");
const quoteText = document.getElementById("quote-text");
const quoteAuthor = document.getElementById("quote-author");
const historyList = document.getElementById("history-list");
const message = document.getElementById("message");

const moodCards = document.querySelectorAll(".mood-card");
const selectedMoodText = document.getElementById("selected-mood");
const findMoodBtn = document.getElementById("find-mood-quote");

let selectedMood = null;


// Display quote history
function displayHistory(quotes) {
    historyList.innerHTML = "";

    if (!quotes || quotes.length === 0) {
        historyList.innerHTML = `
            <p class="empty-message">
                Your beautiful moments will appear here.
            </p>
        `;
        return;
    }

    quotes.forEach((quote) => {
        const card = document.createElement("div");
        card.className = "history-card";

        const text = document.createElement("p");
        text.textContent = `"${quote.text}"`;

        const author = document.createElement("h4");
        author.textContent = `— ${quote.author}`;

        const mood = document.createElement("small");
        mood.textContent = `Mood: ${quote.mood || "General"}`;

        const date = document.createElement("small");
        date.textContent = `Saved on: ${quote.fetched_at}`;

        card.appendChild(text);
        card.appendChild(author);
        card.appendChild(mood);
        card.appendChild(date);

        historyList.appendChild(card);
    });
}


// Load existing quote history
async function loadHistory() {
    try {
        const response = await fetch("/history");

        if (!response.ok) {
            throw new Error("Unable to load history");
        }

        const quotes = await response.json();
        displayHistory(quotes);

    } catch (error) {
        historyList.textContent =
            "Unable to load quote history. Please refresh the page.";
    }
}


// Generate a general random quote
async function generateQuote() {

    generateBtn.disabled = true;
    generateBtn.textContent = "Finding inspiration...";

    message.textContent = "";

    try {
        const response = await fetch("/generate");
        const data = await response.json();

        if (data.success) {
            quoteText.textContent = `"${data.quote}"`;
            quoteAuthor.textContent = `— ${data.author}`;

            message.textContent = "A little inspiration for your day!";

            displayHistory(data.history);

        } else {
            message.textContent = data.message;
            displayHistory(data.history);
        }

    } catch (error) {
        message.textContent =
            "Something went wrong. Please try again later.";

    } finally {
        generateBtn.disabled = false;
        generateBtn.innerHTML = 'Generate New Quote <span>✧</span>';
    }
}


// Select a mood
moodCards.forEach((card) => {

    card.addEventListener("click", () => {

        moodCards.forEach((item) => {
            item.classList.remove("selected");
        });

        card.classList.add("selected");

        selectedMood = card.dataset.mood;

        const moodName = card.querySelector(".mood-name").textContent;

        selectedMoodText.textContent =
            `You are feeling ${moodName}. Let's find something special for you!`;

        message.textContent = "";
    });

});


// Generate a mood-based quote
async function generateMoodQuote() {

    if (!selectedMood) {
        selectedMoodText.textContent =
            "Please choose your mood first! ♡";
        return;
    }

    findMoodBtn.disabled = true;
    findMoodBtn.textContent = "Finding your quote...";

    message.textContent = "";

    try {

        const response = await fetch("/generate-mood", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                mood: selectedMood
            })
        });

        const data = await response.json();

        if (!response.ok || !data.success) {
            throw new Error(data.message || "Unable to find a quote.");
        }

        quoteText.textContent = `"${data.quote}"`;
        quoteAuthor.textContent = `— ${data.author}`;

        message.textContent =
            `A little inspiration for your ${data.mood.toLowerCase()} mood! ♡`;

        displayHistory(data.history);

        document.getElementById("quote-section").scrollIntoView({
            behavior: "smooth"
        });

    } catch (error) {

        message.textContent =
            error.message || "Something went wrong. Please try again.";

    } finally {

        findMoodBtn.disabled = false;
        findMoodBtn.innerHTML = 'Find My Quote <span>✧</span>';
    }
}


// Button events
generateBtn.addEventListener("click", generateQuote);

findMoodBtn.addEventListener("click", generateMoodQuote);


// Load history when website opens
document.addEventListener("DOMContentLoaded", loadHistory);
