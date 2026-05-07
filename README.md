# 📄 Automated Report Sender (PDF + Email)

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white)
![Gmail](https://img.shields.io/badge/Gmail-D14836?style=for-the-badge&logo=gmail&logoColor=white)

Un pipeline de automatización empresarial que **procesa datos de ventas, genera gráficos profesionales, ensambla un reporte ejecutivo en PDF y lo envía automáticamente por correo electrónico** a una lista de destinatarios.

Este proyecto demuestra la capacidad de un **Data Analyst** para automatizar procesos manuales y ahorrar horas de trabajo a las áreas de negocio.

## 🎯 Problema que Resuelve

En muchas empresas, los analistas pierden horas cada semana armando reportes de ventas en PowerPoint o Word de forma manual. Este script **elimina ese trabajo repetitivo por completo**: se conecta a los datos, calcula los KPIs, dibuja los gráficos, arma un PDF corporativo y lo manda por email. Todo en segundos.

## 🏗️ Arquitectura del Proyecto

```
automated-report-sender/
├── main.py                    # Orquestador del pipeline completo
├── requirements.txt           # Dependencias del proyecto
├── data/
│   └── generate_data.py       # Generador de datos corporativos simulados
├── src/
│   ├── data_processor.py      # Calcula KPIs y agrega datos
│   ├── chart_generator.py     # Genera gráficos PNG (Seaborn/Matplotlib)
│   ├── report_builder.py      # Ensambla el PDF ejecutivo (fpdf2)
│   └── email_sender.py        # Envía el PDF por Gmail SMTP
└── reports/                   # Directorio de salida (PDF + gráficos)
```

## 📊 ¿Qué incluye el Reporte PDF?

1. **KPIs Principales:** Ingresos totales, ticket promedio, mejor sucursal, mejor categoría y mejor vendedor.
2. **Gráfico de Barras:** Ingresos por sucursal.
3. **Gráfico de Torta:** Distribución porcentual por categoría de producto.
4. **Gráfico de Línea:** Tendencia mensual de ingresos con área sombreada.
5. **Tabla Ranking:** Top 5 vendedores del período.

## 🛠️ Tecnologías Utilizadas

| Tecnología | Uso |
|---|---|
| `pandas` | Procesamiento y análisis de datos |
| `matplotlib` / `seaborn` | Visualización y generación de gráficos |
| `fpdf2` | Construcción del documento PDF |
| `smtplib` | Envío de emails con archivos adjuntos |
| `python-dotenv` | Gestión segura de credenciales |

## 🚀 Instalación y Uso

1. Clonar el repositorio:
```bash
git clone https://github.com/felipemartinezbs/automated-report-sender.git
cd automated-report-sender
```

2. Crear y activar el entorno virtual:
```bash
python -m venv venv
venv\Scripts\activate
```

3. Instalar dependencias:
```bash
pip install -r requirements.txt
```

4. Generar los datos de ejemplo:
```bash
python data/generate_data.py
```

5. Ejecutar el pipeline completo:
```bash
python main.py
```

El reporte PDF se generará automáticamente en la carpeta `reports/`.

## 📧 Configuración de Email (Opcional)

Para activar el envío real de emails, crea un archivo `.env` en la raíz del proyecto:
```env
SENDER_EMAIL=tu_correo@gmail.com
SENDER_PASSWORD=tu_app_password
```
*(Requiere una "App Password" de Gmail. [Ver instrucciones de Google](https://support.google.com/accounts/answer/185833))*

## 📝 Próximos Pasos (Roadmap)
- [ ] Programar ejecución automática diaria con GitHub Actions o Cron.
- [ ] Agregar soporte para múltiples destinatarios desde un archivo CSV.
- [ ] Integrar conexión directa a bases de datos SQL (PostgreSQL/MySQL).

---
*Desarrollado por [Felipe Martinez](https://github.com/felipemartinezbs)*
