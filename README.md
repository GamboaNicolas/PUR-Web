# PUR Static Demo

Demo estática simple inspirada en PUR Rosario para probar deploy en Cloudflare Pages.

## Qué es

Una página estática hecha con:

- `index.html`
- `styles.css`
- `script.js`

No usa Streamlit, Python, Node, React ni dependencias externas. Por eso es apta para un deploy estático simple.

## Estructura

```text
pur_static_demo/
├── index.html
├── styles.css
├── script.js
├── _headers
├── 404.html
└── README.md
```

## Probar localmente

Podés abrir `index.html` directamente en el navegador.

También podés correr un servidor local simple:

```bash
python -m http.server 8000
```

Y abrir:

```text
http://localhost:8000
```

## Deploy en Cloudflare Pages

### Opción A: Direct Upload

1. Entrar a Cloudflare Dashboard.
2. Ir a **Workers & Pages**.
3. Crear una app de tipo **Pages**.
4. Elegir **Direct Upload** o **Drag and drop**.
5. Subir la carpeta `pur_static_demo` o el ZIP.
6. Deploy.

### Opción B: GitHub

1. Subir estos archivos a un repo.
2. En Cloudflare Pages elegir **Connect to Git**.
3. Framework preset: **None**.
4. Build command: dejar vacío o usar `exit 0`.
5. Build output directory: raíz del proyecto (`/` o `.` según cómo lo pida la UI).
6. Deploy.

## Nota

Esta demo no busca replicar todo el sitio original. Es una versión mínima para validar hosting, estilos y navegación.
