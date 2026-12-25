"""Run Git practice in a disposable directory, keeping the transcript only."""
from pathlib import Path
import subprocess
import tempfile


def main():
    transcript = []
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        repo = root / "sandwich"
        repo.mkdir()

        def git(*args, cwd=repo):
            result = subprocess.run(["git", *args], cwd=cwd, text=True,
                                    stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=True)
            transcript.append("$ git " + " ".join(args) + "\n" + result.stdout)
            return result.stdout.strip()

        git("init", "-b", "main")
        git("config", "user.name", "Lab Student")
        git("config", "user.email", "lab-student@example.invalid")
        for name, content in [
            ("burger.txt", "steak\nsalade\ntomate\ncornichon\nfromage\n"),
            ("hot_dog.txt", "saucisse\npain\nmoutarde\n"),
            ("jambon_beurre.txt", "baguette\njambon\nbeurre\n"),
        ]:
            (repo / name).write_text(content)
            git("add", name)
            git("commit", "-m", f"Add {name}")
        for name, line in [("hot_dog.txt", "ketchup"), ("burger.txt", "oignon"), ("jambon_beurre.txt", "salade")]:
            with (repo / name).open("a") as file:
                file.write(line + "\n")
            git("diff", "--", name)
            git("add", name)
            git("diff", "--cached", "--", name)
            git("commit", "-m", f"Add {line} to {name}")

        with (repo / "burger.txt").open("a") as file:
            file.write("pickles\n")
        git("add", "burger.txt")
        git("reset", "--", "burger.txt")
        git("status", "--short")
        git("checkout", "--", "burger.txt")
        old = git("rev-parse", "HEAD~2")
        git("checkout", "--detach", old)
        git("status", "--short", "--branch")
        git("checkout", "main")

        remote = root / "remote.git"
        git("init", "--bare", str(remote))
        git("remote", "add", "origin", str(remote))
        git("push", "-u", "origin", "main")
        copy = root / "second-copy"
        git("clone", "-b", "main", str(remote), str(copy))
        git("checkout", "-b", "fr-main")
        (repo / "menu.txt").write_text("Menu français\n")
        git("add", "menu.txt")
        git("commit", "-m", "Add French menu")
        git("checkout", "main")
        git("merge", "--no-ff", "fr-main", "-m", "Merge French menu")
        git("push", "origin", "main")
        git("pull", "--ff-only", cwd=copy)
        git("log", "--graph", "--oneline", "--all")
        git("status", "--short")
    (Path(__file__).resolve().parent / "transcript.txt").write_text("\n".join(transcript))
    print("Git practice passed; transcript written to git-labs/transcript.txt")


if __name__ == "__main__":
    main()
