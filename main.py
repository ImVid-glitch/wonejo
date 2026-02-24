from entidades.publicacion import Publicacion
from datetime import datetime
from entidades.usuario import Usuario
from entidades.comentario import Comentario

user = Usuario("michael",
               "KAT.W.BlUD",
               "michaeljacksn@gmail.com")

user2 = Usuario("rick",
                "DRKSHDW",
                "ricksitomigel@gmail.com")

user3 = Usuario("manue",
                "WEYOLL",
                "manuelongo@gmail.com")

comentario1 = Comentario("vetealaverga se quebraron a un tioXD",
                         20,
                         533,
                         user2,
                         datetime.now())

comentario2 = Comentario("joder me tablearon",
                         2032,
                         0,
                         user3,
                         datetime.now())

comentarios = [comentario1, comentario2]

post = Publicacion("ARMENSE CON RIFLES Y FUSKAS AHI VIENEN LOS CUATRO LETRAS",
                    "SE QUEBRARON AL MECHNO",
                    datetime.now,
                    user,
                    comentarios) 

print("===END===")