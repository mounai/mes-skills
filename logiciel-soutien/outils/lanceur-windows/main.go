// Lanceur Windows du logiciel de soutien : le programme contient toute l'application,
// la copie dans %LOCALAPPDATA%\LogicielSoutien (toujours au même endroit, pour que le
// navigateur retrouve les données enregistrées) puis ouvre index.html.
package main

import (
	"embed"
	"io/fs"
	"os"
	"os/exec"
	"path/filepath"
	"syscall"
)

//go:embed app
var appFS embed.FS

func main() {
	base := os.Getenv("LOCALAPPDATA")
	if base == "" {
		base = os.TempDir()
	}
	dest := filepath.Join(base, "LogicielSoutien")
	_ = fs.WalkDir(appFS, "app", func(p string, d fs.DirEntry, err error) error {
		if err != nil {
			return err
		}
		rel, _ := filepath.Rel("app", filepath.FromSlash(p))
		cible := filepath.Join(dest, rel)
		if d.IsDir() {
			return os.MkdirAll(cible, 0o755)
		}
		data, err := appFS.ReadFile(p)
		if err != nil {
			return err
		}
		return os.WriteFile(cible, data, 0o644)
	})
	index := filepath.Join(dest, "index.html")
	cmd := exec.Command("rundll32", "url.dll,FileProtocolHandler", index)
	cmd.SysProcAttr = &syscall.SysProcAttr{HideWindow: true}
	_ = cmd.Start()
}
