import streamlit as st

# =====================================
# NODE
# =====================================

class Node:
    def __init__(self, nama, kategori, harga, jumlah, total):
        self.nama = nama
        self.kategori = kategori
        self.harga = harga
        self.jumlah = jumlah
        self.total = total
        self.next = None


# =====================================
# LINKED LIST
# =====================================

class LinkedList:
    def __init__(self):
        self.head = None

    # Tambah data
    def tambah(self, nama, kategori, harga, jumlah, total):

        node_baru = Node(
            nama,
            kategori,
            harga,
            jumlah,
            total
        )

        if self.head is None:
            self.head = node_baru

        else:
            current = self.head

            while current.next:
                current = current.next

            current.next = node_baru

    # Tampilkan data
    def tampilkan(self):

        data = []

        current = self.head

        while current:

            data.append({
                "Nama": current.nama,
                "Kategori": current.kategori,
                "Harga Tiket": f"Rp {current.harga:,}",
                "Jumlah Tiket": current.jumlah,
                "Total Harga": f"Rp {current.total:,}"
            })

            current = current.next

        return data

    # Cari data
    def cari(self, nama):

        current = self.head

        while current:

            if current.nama.lower() == nama.lower():
                return current

            current = current.next

        return None

    # Hapus data
    def hapus(self, nama):

        current = self.head
        prev = None

        while current:

            if current.nama.lower() == nama.lower():

                if prev is None:
                    self.head = current.next

                else:
                    prev.next = current.next

                return True

            prev = current
            current = current.next

        return False


# =====================================
# SESSION STATE
# =====================================

if "tiket" not in st.session_state:
    st.session_state.tiket = LinkedList()


# =====================================
# HARGA TIKET
# =====================================

harga_tiket = {
    "VIP": 5000000,
    "CAT 1": 3000000,
    "CAT 2": 2000000,
    "CAT 3": 1000000
}


# =====================================
# HEADER
# =====================================

st.title("🎤 Tiket Konser Justin Bieber")

st.write(
    "Sistem Pemesanan Tiket Konser Justin Bieber menggunakan Linked List"
)

# =====================================
# INFO HARGA
# =====================================

st.subheader("🎫 Daftar Harga Tiket")

st.info("""
VIP    : Rp 5.000.000

CAT 1  : Rp 3.000.000

CAT 2  : Rp 2.000.000

CAT 3  : Rp 1.000.000
""")

# =====================================
# FORM PEMESANAN
# =====================================

st.subheader("📝 Form Pemesanan")

nama = st.text_input("Nama Pemesan")

kategori = st.selectbox(
    "Pilih Kategori Tiket",
    ["VIP", "CAT 1", "CAT 2", "CAT 3"]
)

jumlah = st.number_input(
    "Jumlah Tiket",
    min_value=1,
    step=1
)

harga = harga_tiket[kategori]

total = harga * jumlah

st.write(f"### Harga Tiket : Rp {harga:,}")
st.write(f"### Total Harga : Rp {total:,}")

if st.button("Tambah Pemesan"):

    if nama == "":
        st.warning("Masukkan nama terlebih dahulu!")

    else:

        st.session_state.tiket.tambah(
            nama,
            kategori,
            harga,
            jumlah,
            total
        )

        st.success("✅ Pemesan berhasil ditambahkan")


# =====================================
# DAFTAR PEMESAN
# =====================================

st.subheader("📋 Daftar Pemesan")

data = st.session_state.tiket.tampilkan()

if data:
    st.table(data)

else:
    st.info("Belum ada data pemesan")


# =====================================
# CARI PEMESAN
# =====================================

st.subheader("🔍 Cari Pemesan")

nama_cari = st.text_input(
    "Masukkan nama yang dicari"
)

if st.button("Cari Pemesan"):

    hasil = st.session_state.tiket.cari(
        nama_cari
    )

    if hasil:

        st.success("Data ditemukan")

        st.write(f"Nama : {hasil.nama}")
        st.write(f"Kategori : {hasil.kategori}")
        st.write(f"Harga Tiket : Rp {hasil.harga:,}")
        st.write(f"Jumlah Tiket : {hasil.jumlah}")
        st.write(f"Total Harga : Rp {hasil.total:,}")

    else:
        st.error("Data tidak ditemukan")


# =====================================
# HAPUS PEMESAN
# =====================================

st.subheader("🗑 Hapus Pemesan")

nama_hapus = st.text_input(
    "Masukkan nama yang akan dihapus"
)

if st.button("Hapus Pemesan"):

    berhasil = st.session_state.tiket.hapus(
        nama_hapus
    )

    if berhasil:
        st.success(
            f"Data {nama_hapus} berhasil dihapus"
        )
        st.rerun()

    else:
        st.error("Data tidak ditemukan")