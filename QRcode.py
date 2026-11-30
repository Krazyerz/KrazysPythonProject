import qrcode

# Enter a choosen link
# Masukkan link yang nak dijadikan qrcode
url = input("ENTER THE URL: ").strip()

# QR Code image location
# lokasi gmbr qrcode
file_path = "C:\\Users\\ADMIN\\Desktop\\qrcode.png" 

# To create the QRcode Object
# untuk buat objek qrcode
qr = qrcode.QRCode() 

# Add the URL into the QR 
# untuk meletakkan url ke dalam qr
qr.add_data(url) 

# Generating the QRcode Visual
# buat visual qrcode
img = qr.make_image() 

# Save the QRcode in the file_path variable
# menyimpan qrcode ke dalam file_path
img.save(file_path)

# To tell the user the Qrcode has been created
# nak bagitahu user yang qrcode dh siap
print("QR telah dibuat!")

