// Personal details live here so they are easy to update.
// Leave a value empty until you are ready to publish that contact method.
const CONTACT = {
  github: "https://github.com/sant0xdev",   // Example: https://github.com/your-username
  linkedin: "https://www.linkedin.com/in/santhosh-s-48986a420/", // Example: https://www.linkedin.com/in/your-profile
  email: "santhosh.s@iiitb.ac.in"     // Example: name@example.com
};

const portraitElement = document.querySelector("#portrait");
const terminalForm = document.querySelector("#terminal-form");
const terminalInput = document.querySelector("#terminal-input");
const terminalOutput = document.querySelector("#terminal-output");

async function loadPortrait() {
  if (!portraitElement) return;

  try {
    const response = await fetch("assets/portrait.txt", { cache: "no-cache" });
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const portrait = await response.text();
    if (!portrait.trim()) throw new Error("The portrait file is empty.");
    portraitElement.textContent = portrait;
  } catch (error) {
    portraitElement.textContent =
      "Portrait not found.\n\nRun your ASCII generator and save the output as:\nassets/portrait.txt";
    console.warn("Could not load assets/portrait.txt:", error);
  }
}

function renderContactLinks() {
  const container = document.querySelector("#contact-links");
  if (!container) return;

  const links = [];
  if (CONTACT.github.trim()) {
    links.push({ label: "GitHub", href: CONTACT.github.trim() });
  }
  if (CONTACT.linkedin.trim()) {
    links.push({ label: "LinkedIn", href: CONTACT.linkedin.trim() });
  }
  if (CONTACT.email.trim()) {
    links.push({ label: "Email", href: `mailto:${CONTACT.email.trim()}` });
  }

  container.replaceChildren();

  if (links.length === 0) {
    const note = document.createElement("p");
    note.className = "contact-placeholder";
    note.textContent = "Add your GitHub, LinkedIn and email details near the top of js/main.js.";
    container.append(note);
    return;
  }

  for (const item of links) {
    const link = document.createElement("a");
    link.className = "contact-link";
    link.href = item.href;
    link.textContent = `${item.label} ↗`;
    if (!item.href.startsWith("mailto:")) {
      link.target = "_blank";
      link.rel = "noopener noreferrer";
    }
    container.append(link);
  }
}

function appendTerminalLine(text, className = "terminal-result") {
  const line = document.createElement("p");
  line.className = className;
  line.textContent = text;
  terminalOutput.append(line);
  terminalOutput.scrollTop = terminalOutput.scrollHeight;
}

const COMMANDS = {
  help: "Available commands: help, whoami, about, projects, skills, education, contact, clear",
  whoami: "Santhosh — Computer Science student and developer.",
  about: "Interested in software, backend development, systems, mathematics, physics and engineering.",
  projects: "HotelOS — a team project for hotel booking and reservation management. Status: in progress.",
  skills: "Python · C · SQL · FastAPI · Pydantic · SQLite · Argon2 · Linux · Git · Neovim",
  education: "Integrated M.Tech in Computer Science — IIIT Bangalore.",
  contact: "Use the contact links on this page. Add your profiles in js/main.js."
};

function runCommand(rawCommand) {
  const command = rawCommand.trim().toLowerCase();
  if (!command) return;

  appendTerminalLine(`guest@santhosh:~$ ${rawCommand}`, "terminal-echo");

  if (command === "clear") {
    terminalOutput.replaceChildren();
    return;
  }

  const hasCommand = Object.prototype.hasOwnProperty.call(COMMANDS, command);
  const result = hasCommand ? COMMANDS[command] : null;
  if (result !== null) {
    appendTerminalLine(result);
  } else {
    appendTerminalLine(`command not found: ${command}. Type 'help' to see available commands.`);
  }
}

if (terminalForm && terminalInput && terminalOutput) {
  terminalForm.addEventListener("submit", (event) => {
    event.preventDefault();
    runCommand(terminalInput.value);
    terminalInput.value = "";
  });
}

const printButton = document.querySelector("#print-resume");
if (printButton) {
  printButton.addEventListener("click", () => window.print());
}

const yearElement = document.querySelector("#current-year");
if (yearElement) yearElement.textContent = new Date().getFullYear();

loadPortrait();
renderContactLinks();
