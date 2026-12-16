/* Pont minimal entre la page et l'application : ouvrir un support (PowerPoint, Word, modèle Excel). */
const { contextBridge, ipcRenderer } = require("electron");
contextBridge.exposeInMainWorld("bureau", { ouvrir: chemin => ipcRenderer.invoke("ouvrir-ressource", chemin) });
