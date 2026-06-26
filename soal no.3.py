def bubble_sort(paket):
    n = len(paket)
    iterasi = 0

    for i in range(n - 1):
        iterasi += 1

        for j in range(n - i - 1):
            if paket[j][1] > paket[j + 1][1]:
                paket[j], paket[j + 1] = paket[j + 1], paket[j]

        print(f"\nIterasi ke-{iterasi}")
        for data in paket:
            print(data)

    print("\nJumlah Iterasi :", iterasi)


pengiriman = [
    ["Paket A", 5],
    ["Paket B", 2],
    ["Paket C", 7],
    ["Paket D", 3],
    ["Paket E", 1]
]

print("DATA SEBELUM DIURUTKAN")
for data in pengiriman:
    print(data)

bubble_sort(pengiriman)

print("\nDATA SETELAH DIURUTKAN")
for i, data in enumerate(pengiriman, start=1):
    print(f"{i}. {data[0]} : {data[1]} hari")