import hashlib
import time

# Параметри блоку
previous_block_hash = "0000000000000000000b7f7c7e1d8f2a5e6f5a6c8d7e9f7b6a1d5c3e2b9f1a0b"
merkle_root = "4b8e16e04b4cbeffed5e6e3cb16b54092b716d66e5b6e6396f9467db7ee7f96f"
timestamp = int(time.time())   # поточний unix-час

difficulty_prefix = "00000"     # цільова складність: хеш має починатися з '0000'

nonce = 0
start = time.time()

print("Починаємо майнінг...")

while True:
    # Формуємо заголовок блоку
    block_header = f"{previous_block_hash}{merkle_root}{timestamp}{nonce}"

    # Обчислюємо SHA-256
    block_hash = hashlib.sha256(block_header.encode()).hexdigest()
    print(f"Nonce try: {nonce}")
    # Перевіряємо, чи відповідає складності
    if block_hash.startswith(difficulty_prefix):
        print("\nБлок знайдено!")
        print(f"Nonce: {nonce}")
        print(f"Хеш блоку: {block_hash}")
        print(f"Час майнінгу: {round(time.time() - start, 3)} сек")
        break

    nonce += 1
