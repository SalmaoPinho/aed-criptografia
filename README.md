# Implementação SHA-256 em Python

Uma implementação educacional do algoritmo de hash criptográfico SHA-256 (Secure Hash Algorithm 256-bit) em Python puro, desenvolvida para fins de aprendizado em Algoritmos e Estruturas de Dados.

## 📋 Descrição

Este projeto implementa o algoritmo SHA-256 do zero, sem utilizar bibliotecas de hash externas (exceto para verificação). O SHA-256 é um algoritmo de hash criptográfico que produz um valor de hash de 256 bits (32 bytes) a partir de uma entrada de tamanho arbitrário.

## 🎯 Características

- ✅ Implementação completa do algoritmo SHA-256 seguindo a especificação FIPS 180-4
- ✅ Orientação a objetos com a classe `SHA256`
- ✅ Análise de complexidade Big O documentada
- ✅ Suite de testes para verificação de corretude
- ✅ Interface de linha de comando interativa
- ✅ Código totalmente comentado em português

## 📁 Estrutura do Projeto

```
aed-criptografia/
├── sha256.py           # Implementação principal do algoritmo SHA-256
├── main.py             # Interface de linha de comando
├── verify_sha256.py    # Testes de verificação
├── entrega.txt         # Arquivo de entrega consolidado
└── README.md           # Este arquivo
```

## 🔧 Arquivos

### `sha256.py`
Contém a classe `SHA256` com a implementação completa do algoritmo:
- Valores iniciais de hash (H)
- Constantes de rodada (K)
- Funções auxiliares (rotação, escolha, maioria, sigma, gamma)
- Processamento de blocos de 512 bits
- Padding e geração do digest final

### `main.py`
Interface de linha de comando para gerar hashes SHA-256:
- Aceita entrada via argumentos ou prompt interativo
- Valor padrão: "hello world"

### `verify_sha256.py`
Suite de testes que compara a implementação com `hashlib.sha256`:
- Testa strings vazias
- Testa strings curtas e longas
- Valida corretude da implementação

## 🚀 Como Usar

### Requisitos

- Python 3.6 ou superior
- Nenhuma dependência externa (exceto `hashlib` para verificação)

### Instalação

```bash
git clone <url-do-repositorio>
cd aed-criptografia
```

### Execução

#### Modo Interativo

```bash
python main.py
```

Você será solicitado a digitar uma string. Pressione Enter para usar o valor padrão "hello world".

#### Com Argumentos

```bash
python main.py "sua mensagem aqui"
```

#### Exemplos

```bash
# Exemplo 1: Valor padrão
python main.py
# Saída: b94d27b9934d3e08a52e52d7da7dabfac484efe37a5380ee9088f7ace2efcde9

# Exemplo 2: String customizada
python main.py "abc"
# Saída: ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad

# Exemplo 3: Frase completa
python main.py "The quick brown fox jumps over the lazy dog"
# Saída: d7a8fbb307d7809469ca9abcb0082e4f8d5651e46d3cdb762d02d0bf37c9e592
```

### Verificação

Para verificar se a implementação está correta:

```bash
python verify_sha256.py
```

Todos os testes devem passar (`[PASS]`).

## 📊 Análise de Complexidade

### Complexidade de Tempo: **O(N)**

O algoritmo SHA-256 processa a mensagem em blocos de 512 bits (64 bytes):

1. **Padding**: O(N) - A mensagem é preenchida até um múltiplo de 512 bits
2. **Message Schedule**: O(1) por bloco - 64 iterações fixas
3. **Função de Compressão**: O(1) por bloco - 64 rodadas de operações bitwise

Como o número de blocos é proporcional ao tamanho da mensagem N (⌈N/512⌉), e cada bloco é processado em tempo constante, a **complexidade total é O(N)**.

### Complexidade de Espaço: **O(1)**

O algoritmo usa memória fixa para:
- 8 variáveis de trabalho (a-h)
- 64 constantes (K)
- 64 palavras do message schedule (W)
- Estado interno do hash

Portanto, a **complexidade de espaço auxiliar é O(1)** (excluindo o espaço da mensagem de entrada).

## 🔬 Detalhes Técnicos

### Componentes do Algoritmo

1. **Valores Iniciais (H)**: Primeiros 32 bits das raízes quadradas dos primeiros 8 números primos
2. **Constantes (K)**: Primeiros 32 bits das raízes cúbicas dos primeiros 64 números primos
3. **Funções Lógicas**:
   - `Ch(x,y,z)`: Função de escolha
   - `Maj(x,y,z)`: Função de maioria
   - `Σ₀(x)`, `Σ₁(x)`: Funções sigma
   - `σ₀(x)`, `σ₁(x)`: Funções gamma
   - `ROTR(x,n)`: Rotação circular à direita

### Processo de Hashing

1. **Padding**: Adiciona bit '1', bits '0', e comprimento da mensagem
2. **Parsing**: Divide a mensagem em blocos de 512 bits
3. **Message Schedule**: Expande cada bloco para 64 palavras de 32 bits
4. **Compressão**: 64 rodadas de operações bitwise
5. **Output**: Concatena os 8 valores de hash finais (256 bits)

## 🧪 Casos de Teste

| Entrada | Hash SHA-256 Esperado |
|---------|----------------------|
| `""` (vazio) | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `"abc"` | `ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad` |
| `"hello world"` | `b94d27b9934d3e08a52e52d7da7dabfac484efe37a5380ee9088f7ace2efcde9` |
| `"The quick brown fox jumps over the lazy dog"` | `d7a8fbb307d7809469ca9abcb0082e4f8d5651e46d3cdb762d02d0bf37c9e592` |

## 📚 Referências

- [FIPS 180-4: Secure Hash Standard (SHS)](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.180-4.pdf)
- [RFC 6234: US Secure Hash Algorithms](https://tools.ietf.org/html/rfc6234)
- [SHA-2 - Wikipedia](https://en.wikipedia.org/wiki/SHA-2)

## 👨‍💻 Autor

Desenvolvido como projeto educacional para a disciplina de Algoritmos e Estruturas de Dados.

## 📄 Licença

Este projeto é de código aberto e está disponível para fins educacionais.

---

**Nota**: Esta é uma implementação educacional. Para uso em produção, utilize bibliotecas criptográficas estabelecidas como `hashlib` (Python) ou OpenSSL.
