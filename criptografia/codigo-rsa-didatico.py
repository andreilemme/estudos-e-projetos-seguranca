# RSA - Demonstração Laboratorial com "Alvarenga" e "Mendes"

# Função para calcular o inverso multiplicativo
def modinv(a, m):
    for i in range(1, m):
        if (a * i) % m == 1:
            return i
    return None

# Função de exponenciação modular
def mod_exp(base, exp, mod):
    result = 1
    base = base % mod
    while exp > 0:
        if exp % 2 == 1:
            result = (result * base) % mod
        exp = exp // 2
        base = (base * base) % mod
    return result

# Conversão de letras para números (A=1, ..., Z=26)
def text_to_numbers(text):
    return [ord(c.upper()) - 64 for c in text if c.isalpha()]

def numbers_to_text(nums):
    return ''.join(chr(n + 64) for n in nums)

# ======= Geração de Chaves =======
p, q = 13, 19
n = p * q
phi = (p - 1) * (q - 1)
e = 5
d = modinv(e, phi)

print(f"Chave pública: (e={e}, n={n})")
print(f"Chave privada: (d={d}, n={n})")

# ======= Cifragem e Decifragem =======
def rsa_encrypt(nums, e, n):
    return [mod_exp(m, e, n) for m in nums]

def rsa_decrypt(nums, d, n):
    return [mod_exp(c, d, n) for c in nums]

sobrenomes = ["ALVARENENGA", "MENDES"]

for nome in sobrenomes:
    m_vals = text_to_numbers(nome)
    cifrada = rsa_encrypt(m_vals, e, n)
    decifrada = rsa_decrypt(cifrada, d, n)
    print(f"\nSobrenome: {nome}")
    print(f"Cifrada: {cifrada}")
    print(f"Decifrada: {numbers_to_text(decifrada)}")
