import matplotlib.pyplot as plt
import pandas as pd

# Data
data = {
    'Category': [
        'Dramas', 'Comedies', 'Action', 'Children', 'Documentaries', 
        'Stand-Up', 'Horror Movies', 'International Movies', 'Classic Movies', 
        'Thrillers', 'International TV', 'Crime TV', 'Uncategorized', 
        'British TV', 'Independent Movies', 'Anime Features', 'Music', 
        'Cult Movies', 'Sci-Fi', 'Kids', 'Anime Series', 'Docuseries', 
        'TV Shows', 'TV Comedies', 'Romantic Movies', 'TV Action', 
        'Romantic TV', 'TV Horror', 'Classic', 'Reality TV', 'LGBTQ Movies'
    ],
    'Count': [
        1342, 1029, 696, 421, 352, 283, 238, 100, 69, 49, 39, 30, 25, 
        20, 20, 18, 14, 11, 11, 10, 9, 7, 4, 3, 3, 2, 1, 1, 1, 1, 1
    ]
}

# Membuat DataFrame
df = pd.DataFrame(data)

# Mengurutkan data berdasarkan jumlah (dari yang terbesar)
df_sorted = df.sort_values('Count', ascending=False)

# Mengambil 15 kategori teratas untuk keterbacaan yang lebih baik
df_top15 = df_sorted.head(15)

# Membuat plot
plt.figure(figsize=(16, 10))
bars = plt.bar(df_top15['Category'], df_top15['Count'])

# Menambahkan label dan judul
plt.xlabel('Kategori', fontsize=12)
plt.ylabel('Jumlah Film', fontsize=12)
plt.title('15 Kategori Film Terpopuler', fontsize=16)

# Memutar label sumbu x untuk keterbacaan yang lebih baik
plt.xticks(rotation=45, ha='right')

# Menambahkan nilai di atas setiap bar
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, height,
            f'{height:,}', ha='center', va='bottom', fontsize=10)

# Menyesuaikan batasan sumbu y
plt.ylim(0, max(df_top15['Count']) * 1.1)

# Mengatur layout dan menampilkan grid
plt.tight_layout()
plt.grid(axis='y', linestyle='--', alpha=0.7)

# Menampilkan plot
plt.show()