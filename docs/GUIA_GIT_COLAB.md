# Guía rápida: Git + Colab para el equipo

## Opción A — Solo Colab (recomendada si no usas Git en tu PC)

1. **Abrir tu notebook:** Colab → *Archivo → Abrir notebook* → pestaña **GitHub** → escribe
   `Hugo275-maker/banco_ProyFinal_AM` → elige **tu rama** (p. ej. `eda-roger`) → abre tu notebook.
2. En la primera celda cambia `RAMA = "main"` por tu rama si quieres leer archivos que tú ya subiste.
3. **Guardar el notebook:** *Archivo → Guardar una copia en GitHub* → repositorio `banco_ProyFinal_AM`,
   **tu rama**, misma ruta (`notebooks/01_EDA.ipynb`), mensaje corto ("EDA: top-2-box y correlaciones").
4. **Subir los CSV y figuras que generaste** (Colab no los sube solo):
   - En Colab, panel de archivos (📁) → `banco_ProyFinal_AM/data/processed/` y `reports/figuras/` → clic derecho → *Descargar*.
   - En GitHub, cambia a tu rama → entra a la carpeta → **Add file → Upload files** → arrastra los archivos → *Commit*.
5. Cuando termines una entrega, avisa en el grupo: Hugo abre el *Pull Request* de tu rama a `main` y lo fusiona.

## Opción B — Git en tu PC (VS Code / terminal)

```bash
git clone https://github.com/Hugo275-maker/banco_ProyFinal_AM.git
cd banco_ProyFinal_AM
git checkout eda-roger            # tu rama
pip install -r requirements.txt
# ... trabajas en tu notebook ...
git add notebooks/01_EDA.ipynb data/processed/ reports/figuras/
git commit -m "EDA: calidad de datos y top-2-box"
git push
```

Para traer lo último de `main` (p. ej. los scores de Deivis) a tu rama:

```bash
git checkout cluster-ana
git pull origin main
```

## Repo privado

Si el repo es privado, la primera celda no puede clonar sin credenciales. Opciones:

- **Más simple:** que Hugo agregue a todos como colaboradores (*Settings → Collaborators*) y cada uno use en Colab un
  *token personal* de GitHub (*Settings → Developer settings → Personal access tokens → Fine-grained*, permiso *Contents: Read and write* sobre este repo).
  Guarda el token en Colab con el ícono de la llave (🔑 *Secretos*) con el nombre `GITHUB_TOKEN` y usa esta URL en la primera celda:

  ```python
  from google.colab import userdata
  REPO_URL = f"https://{userdata.get('GITHUB_TOKEN')}@github.com/Hugo275-maker/banco_ProyFinal_AM.git"
  ```

- **Alternativa:** hacer el repo público mientras dura el proyecto (no tiene datos personales identificables).

## Reglas para no pisarnos

- Cada uno edita **solo su notebook** y solo sube a **su rama**.
- Nadie sube directo a `main` salvo Hugo.
- No renombres columnas ni archivos de `data/processed/`: otros notebooks dependen de ellos.
- Antes de guardar: *Entorno de ejecución → Reiniciar y ejecutar todo*.
