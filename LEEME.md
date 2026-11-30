# Web MDI Latam: guía paso a paso

Idiomas: español (`index.html`), inglés (`en/`) y chino (`zh/`).
Costo: **GitHub Pages es gratis.** El único gasto es el dominio, que ya está pagado en GoDaddy hasta junio de 2028.

---

## Paso 1: crear la organización de la empresa en GitHub (5 min)

1. Entrá a github.com con tu cuenta e ingresá a **github.com/organizations/plan**.
2. Elegí el plan **Free**.
3. Nombre: `mdilatam` (o el que esté libre). Mail de contacto: administracion@mdilatam.com.
4. Marcá "My personal account" (la organización queda a tu nombre como administradora) y terminá.

## Paso 2: crear el repositorio y subir la web (5 min)

1. Dentro de la organización, tocá **New repository**.
2. Nombre: `web`. Dejalo **Public**, porque GitHub Pages gratis lo exige. Tocá **Create repository**.
3. Tocá **uploading an existing file**.
4. Arrastrá **todo el contenido** de esta carpeta: `index.html`, las carpetas `en`, `zh` y `assets`, y los demás archivos. Tienen que quedar sueltos, no dentro de otra carpeta.
5. Abajo, tocá **Commit changes**.

## Paso 3: activar la página (2 min)

1. En el repositorio, andá a **Settings → Pages**.
2. En "Source" elegí **Deploy from a branch**. En la rama poné **main** y en la carpeta **/ (root)**, y tocá **Save**.
3. Esperá unos 2 minutos. Arriba va a aparecer el link de prueba, tipo `https://mdilatam.github.io/web/`. Con ese link ya se la podés mostrar a los jefes.

## Paso 4: conectar www.mdilatam.com (10 min, más la espera)

**En GitHub:** en Settings → Pages → **Custom domain**, escribí `www.mdilatam.com` y tocá **Save**.

**En GoDaddy:** en tu dominio, abrí la pestaña **DNS** (la que está al lado de "Overview").

1. Registros **A** con nombre `@`: borrá los que haya (suelen decir "Parked" o apuntar a GoDaddy) y creá estos 4:
   - A · @ · 185.199.108.153
   - A · @ · 185.199.109.153
   - A · @ · 185.199.110.153
   - A · @ · 185.199.111.153
2. Registro **CNAME** con nombre `www`: editalo (o crealo) para que apunte a `mdilatam.github.io`. Si la organización tiene otro nombre, usá ese nombre seguido de `.github.io`.
3. ⚠️ **No toques los registros MX, TXT ni "autodiscover".** Son los del correo @mdilatam.com. Si los borrás, se corta el mail.

Puede tardar de 10 minutos a 24 horas. Cuando GitHub muestre el tilde verde, marcá **Enforce HTTPS**.

## Paso 5: activar el formulario (1 min)

Cuando la web esté online, mandá un mensaje de prueba desde Contacto. A **administracion@mdilatam.com** le llega un mail de FormSubmit: tocá **Activate**. Desde ese momento, todos los contactos llegan a administración con copia a m.bazarian@mdilatam.com.

## Paso 6: cuando la aprueben

La web está en "modo presentación": Google no la muestra en búsquedas. Cuando la aprueben, cambiá `NOINDEX = True` a `False` en `build.py` y volvé a correrlo (o pedíselo a Claude). Después volvé a subir los 3 `index.html`.

---

## Cosas para completar

- **Logos de las marcas:** están todos los oficiales y actuales en `assets/marcas/` (Assurant con su isotipo, Claro y Personal tomados de sus sitios; Samsung y Honor; símbolos de Motorola, Huawei y Xiaomi).
- **Ilustraciones 3D:** están en `assets/ilus/`. Se generan con `ilus/gen.py` (colores en la parte de arriba del archivo). Cuáles van en cada lugar se cambia en `FLOW_ILUS` y `METHOD_ILUS` de `build.py`.
- **Franja con texto corriendo:** las palabras se cambian en `MARQUEE`.
- **Chile:** las cuatro operadoras grandes son Entel, Movistar, WOM y Claro. Confirmar con cuáles se trabaja. En `build.py`, en `COUNTRIES`, completar la dirección del laboratorio (`addr` y `maps_q`), las marcas y operadoras con las que se trabaja allá (`partners`) y las fotos (`photos`, guardadas en `assets/lab/`). Las fotos se las pedimos a Dani.
- **Dirección de Argentina:** figura "Balboa 220, Buenos Aires, Argentina". Confirmar la localidad exacta para que Google Maps marque bien el lugar.
- **Frase de contacto:** la arma Martín. Se cambia en `contact_p` (español, inglés y chino).
- **Fotos del laboratorio:** están en `assets/lab/` (fotos reales de Balboa 220). Se cambian en `LAB_PHOTOS`.
- **Editar textos:** están todos en `build.py`, en el diccionario `T` (y en `X` los del mapa, el ecosistema y los banners). Después de editarlos, corré `python3 build.py`.
- **Cifras:** las 4 cifras con contador (países, marcas, laboratorios, pasos) se editan en `stats`. Confirmar que los 3 laboratorios dedicados de Balboa 220 siguen siendo Samsung, Motorola y Assurant.
- **Sección Equipo:** está como maqueta aparte en `maqueta_equipo.html`. Se suma a la web cuando estén las fotos.
