class titip:
  def __init__(self, name, age, sex, day, note):
    self.__name = name
    self.__age = age
    self.__sex = sex
    self.__day = day
    self.__note = note
    self.__price = day*20

  def get_name(self):
    return self.__name
  
  def get_age(self):
    return self.__age
  
  def get_sex(self):
    return self.__sex
  
  def get_day(self):
    return self.__day
  
  def get_note(self):
    return self.__note
  
  def get_price(self):
    return self.__price

listBook, mainLoop, mode1Loop, selector = {}, 1, True, 0

while 1:
  match selector:
    case 0:
      print("""
///////////////////////////////////////////
[1] Tambah kucing yang ingin dititipkan
[2] Cari kucing yang sudah dititipkan
[3] Tampilkan semua kucing yang dititipkan
///////////////////////////////////////////
  """)
      selector = int(input('Pilih opsi yang ingin dituju: '))

    case 1:
      while mode1Loop:
        print(mode1Loop)
        nama = str(input('Masukkan nama kucing anda: ').capitalize())
        umur = int(input('Masukkan umur kucing anda (dalam tahun): '))
        kelamin = str(input('Jenis kelamin kucing: ').capitalize())
        hari = int(input('Berapa lama kucing akan dititipkan? (dalam hari): '))
        catatan = str(input('Catatan tambahan: ').capitalize())

        listBook[nama] = titip(nama, umur, kelamin, hari, catatan)

        ask = str(input('Tambah kucing lagi [Y/N]?: '))
        if ask == 'N':
          mode1Loop, selector = False, 0
        elif ask == 'Y':
          continue
        else:
          print('Masukkan [Y/N] saja')
          ask = str(input('Tambah kucing lagi [Y/N]?: '))

    case 2:
      search = str(input('Cari nama: ').capitalize())
      print()
      if search in listBook:
        print(f'Nama: {listBook[nama].get_name()}')
        print(f'Umur: {listBook[nama].get_age()}tahun')
        print(f'Kelamin: {listBook[nama].get_sex()}')
        print(f'Lama penitipan: {listBook[nama].get_day()}hari')
        print(f'Catatan Tambahan: {listBook[nama].get_note()}')
        print(f'Harga: Rp{listBook[nama].get_price()}.000')
        print()
      else:
        print('Kucing tidak ditemukan')
        search = str(input('Cari nama: '))

      input('Tekan enter untuk keluar')
      selector = 0

    case 3:
      if listBook == {}:
        print('Tidak ada kucing yang dititipkan')
      else:
        for x, p in listBook.items():
          print()
          print(f'Kucing ke - {x}')
          print(f'Nama: {p.get_name()}')
          print(f'Umur: {p.get_age()}tahun')
          print(f'Kelamin: {p.get_sex()}')
          print(f'Lama penitipan: {p.get_day()}hari')
          print(f'Catatan Tambahan: {p.get_note()}')

      print()
      input('Tekan enter untuk keluar')
      selector = 0