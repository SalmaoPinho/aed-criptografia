from sha256 import SHA256
import sys

def main():
    print("Gerador de Hash SHA-256")
    print("-----------------------")
    
    if len(sys.argv) > 1:
        message = " ".join(sys.argv[1:])
    else:
        message = input("Digite uma string para gerar o hash (ou pressione Enter para 'hello world'): ")
        if not message:
            message = "hello world"
            
    print(f"\nEntrada: '{message}'")
    
    hasher = SHA256(message)
    digest = hasher.digest()
    
    print(f"Hash SHA-256: {digest}")

if __name__ == "__main__":
    main()
