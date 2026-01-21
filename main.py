import sqlite3


DB_FILE = "notas.db"


def conectar():
    return sqlite3.connect(DB_FILE)


def criar_tabela():
    with conectar() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS alunos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                nota1 REAL NOT NULL,
                nota2 REAL NOT NULL
            )
            """
        )


def cadastrar_aluno():
    nome = input("Nome do aluno: ").strip()
    nota1 = float(input("Nota 1: ").replace(",", "."))
    nota2 = float(input("Nota 2: ").replace(",", "."))
    with conectar() as conn:
        conn.execute(
            "INSERT INTO alunos (nome, nota1, nota2) VALUES (?, ?, ?)",
            (nome, nota1, nota2),
        )
    print("Aluno cadastrado com sucesso.\n")


def listar_alunos():
    with conectar() as conn:
        alunos = conn.execute(
            "SELECT id, nome, nota1, nota2 FROM alunos ORDER BY nome"
        ).fetchall()
    if not alunos:
        print("Nenhum aluno cadastrado.\n")
        return
    for aluno in alunos:
        media = (aluno[2] + aluno[3]) / 2
        status = "Aprovado" if media >= 6 else "Reprovado"
        print(
            f"ID: {aluno[0]} | {aluno[1]} | Nota1: {aluno[2]} | Nota2: {aluno[3]} | Média: {media:.2f} | {status}"
        )
    print()


def atualizar_notas():
    aluno_id = input("ID do aluno: ").strip()
    nota1 = float(input("Nova Nota 1: ").replace(",", "."))
    nota2 = float(input("Nova Nota 2: ").replace(",", "."))
    with conectar() as conn:
        cur = conn.execute(
            "UPDATE alunos SET nota1 = ?, nota2 = ? WHERE id = ?",
            (nota1, nota2, aluno_id),
        )
    if cur.rowcount == 0:
        print("Aluno não encontrado.\n")
    else:
        print("Notas atualizadas.\n")


def remover_aluno():
    aluno_id = input("ID do aluno: ").strip()
    with conectar() as conn:
        cur = conn.execute("DELETE FROM alunos WHERE id = ?", (aluno_id,))
    if cur.rowcount == 0:
        print("Aluno não encontrado.\n")
    else:
        print("Aluno removido.\n")


def menu():
    print("=== Gerenciador de Notas ===")
    print("1. Cadastrar aluno")
    print("2. Listar alunos")
    print("3. Atualizar notas")
    print("4. Remover aluno")
    print("0. Sair")


def main():
    criar_tabela()
    while True:
        menu()
        opcao = input("Escolha uma opção: ").strip()
        if opcao == "1":
            cadastrar_aluno()
        elif opcao == "2":
            listar_alunos()
        elif opcao == "3":
            atualizar_notas()
        elif opcao == "4":
            remover_aluno()
        elif opcao == "0":
            print("Até mais!")
            break
        else:
            print("Opção inválida.\n")


if __name__ == "__main__":
    main()

