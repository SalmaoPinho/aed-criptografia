import struct

class SHA256:
    """
    Implementação do algoritmo de hash criptográfico SHA-256.
    
    Análise de Complexidade:
    O algoritmo SHA-256 processa a mensagem de entrada em blocos de 512 bits (64 bytes).
    Seja N o tamanho da mensagem em bits.
    
    1. Preenchimento (Padding): A mensagem é preenchida para garantir que seu comprimento seja um múltiplo de 512 bits. 
       Isso envolve adicionar um bit '1', preencher com bits '0' e anexar o comprimento de 64 bits.
       Esta operação é O(N).
       
    2. Escalonamento da Mensagem (Message Schedule): Para cada bloco de 512 bits, é criado um escalonamento de mensagem de 64 palavras de 32 bits.
       Isso leva tempo constante O(1) por bloco (especificamente 64 iterações).
       
    3. Função de Compressão: O loop principal itera 64 vezes para cada bloco, realizando 
       operações bit a bit de tempo constante (AND, XOR, ROTR, ADD).
       Isso é O(1) por bloco.
       
    Complexidade Total:
    Como o número de blocos é proporcional ao comprimento da mensagem N (especificamente teto(N/512)),
    e o processamento de cada bloco leva tempo constante, a complexidade de tempo geral é O(N).
    
    Complexidade de Espaço:
    O algoritmo usa uma quantidade fixa de memória para as variáveis de trabalho (a-h), constantes (K) 
    e o escalonamento da mensagem (W). Portanto, a complexidade de espaço é O(1) de espaço auxiliar 
    (excluindo o espaço para a própria mensagem).
    """

    # Valores iniciais de hash (primeiros 32 bits das partes fracionárias das raízes quadradas dos primeiros 8 primos)
    _H = [
        0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a,
        0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19
    ]

    # Constantes (primeiros 32 bits das partes fracionárias das raízes cúbicas dos primeiros 64 primos)
    _K = [
        0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
        0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
        0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
        0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
        0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
        0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
        0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
        0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2
    ]

    def __init__(self, message=None):
        self._h = self._H[:]  # Copia os valores iniciais de hash
        self._buffer = b''
        self._message_length = 0
        if message:
            self.update(message)

    def _rotr(self, x, n):
        """Rotaciona para a direita (deslocamento circular à direita)"""
        return ((x >> n) | (x << (32 - n))) & 0xFFFFFFFF

    def _ch(self, x, y, z):
        """Função de escolha (Choice): se x então y senão z"""
        return (x & y) ^ (~x & z)

    def _maj(self, x, y, z):
        """Função de maioria (Majority)"""
        return (x & y) ^ (x & z) ^ (y & z)

    def _sigma0(self, x):
        return self._rotr(x, 2) ^ self._rotr(x, 13) ^ self._rotr(x, 22)

    def _sigma1(self, x):
        return self._rotr(x, 6) ^ self._rotr(x, 11) ^ self._rotr(x, 25)

    def _gamma0(self, x):
        return self._rotr(x, 7) ^ self._rotr(x, 18) ^ (x >> 3)

    def _gamma1(self, x):
        return self._rotr(x, 17) ^ self._rotr(x, 19) ^ (x >> 10)

    def update(self, message):
        """Atualiza o objeto hash com um objeto do tipo bytes."""
        if isinstance(message, str):
            message = message.encode('utf-8')
        
        self._buffer += message
        self._message_length += len(message) * 8  # Comprimento em bits

        # Processa blocos completos de 64 bytes
        while len(self._buffer) >= 64:
            self._process_block(self._buffer[:64])
            self._buffer = self._buffer[64:]

    def _process_block(self, block):
        """Processa um bloco de 512 bits."""
        w = [0] * 64
        
        # 1. Prepara o escalonamento da mensagem
        # As primeiras 16 palavras são o próprio bloco
        w[:16] = struct.unpack('!16L', block)
        
        # O restante é derivado das primeiras 16
        for i in range(16, 64):
            w[i] = (self._gamma1(w[i-2]) + w[i-7] + self._gamma0(w[i-15]) + w[i-16]) & 0xFFFFFFFF

        # 2. Inicializa as variáveis de trabalho
        a, b, c, d, e, f, g, h = self._h

        # 3. Loop principal de compressão
        for i in range(64):
            temp1 = (h + self._sigma1(e) + self._ch(e, f, g) + self._K[i] + w[i]) & 0xFFFFFFFF
            temp2 = (self._sigma0(a) + self._maj(a, b, c)) & 0xFFFFFFFF

            h = g
            g = f
            f = e
            e = (d + temp1) & 0xFFFFFFFF
            d = c
            c = b
            b = a
            a = (temp1 + temp2) & 0xFFFFFFFF

        # 4. Adiciona o pedaço comprimido ao valor de hash atual
        self._h[0] = (self._h[0] + a) & 0xFFFFFFFF
        self._h[1] = (self._h[1] + b) & 0xFFFFFFFF
        self._h[2] = (self._h[2] + c) & 0xFFFFFFFF
        self._h[3] = (self._h[3] + d) & 0xFFFFFFFF
        self._h[4] = (self._h[4] + e) & 0xFFFFFFFF
        self._h[5] = (self._h[5] + f) & 0xFFFFFFFF
        self._h[6] = (self._h[6] + g) & 0xFFFFFFFF
        self._h[7] = (self._h[7] + h) & 0xFFFFFFFF

    def digest(self):
        """Retorna o digest dos dados passados para o método update() até agora."""
        # Preenchimento (Padding)
        # Anexa o bit '1'
        padding = b'\x80'
        
        # Anexa bits '0' até que comprimento % 512 == 448
        padding_len = (56 - (len(self._buffer) + 1) % 64) % 64
        padding += b'\x00' * padding_len
        
        # Anexa o comprimento original como um inteiro big-endian de 64 bits
        padding += struct.pack('!Q', self._message_length)
        
        # Processa o(s) bloco(s) final(is)
        # Nota: Trabalhamos em uma cópia para não afetar o estado se digest for chamado várias vezes
        # Para esta tarefa, clonamos o estado para segurança.
        
        temp_buffer = self._buffer + padding
        
        saved_h = self._h[:]
        
        # Processa todos os blocos no temp_buffer
        for i in range(0, len(temp_buffer), 64):
            self._process_block(temp_buffer[i:i+64])
            
        result = b''.join(struct.pack('!L', x) for x in self._h)
        
        # Restaura o estado
        self._h = saved_h
        
        return result.hex()

if __name__ == '__main__':
    # Teste simples
    msg = "hello world"
    hasher = SHA256(msg)
    print(f"Mensagem: {msg}")
    print(f"Hash: {hasher.digest()}")
