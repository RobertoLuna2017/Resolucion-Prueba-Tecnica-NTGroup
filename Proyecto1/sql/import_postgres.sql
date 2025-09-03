-- ================================
-- CREACIÓN DE TABLAS
-- ================================
DROP TABLE IF EXISTS charges;
DROP TABLE IF EXISTS companies;

CREATE TABLE companies (
    company_id VARCHAR(64) PRIMARY KEY,
    company_name VARCHAR(130) NULL
);

CREATE TABLE charges (
    id VARCHAR(64) PRIMARY KEY,
    company_id VARCHAR(64) NOT NULL,
    amount DECIMAL(16,2) NOT NULL,
    status VARCHAR(30) NOT NULL,
    created_at TIMESTAMP NOT NULL,
    updated_at TIMESTAMP NULL,
    FOREIGN KEY (company_id) REFERENCES companies(company_id)
);

-- ================================
-- CARGA DE DATOS DESDE CSV
-- ================================
--  Ajusta las rutas absolutas de los CSV según tu máquina
-- Ejemplo en Linux/Mac: '/home/usuario/etl_project/data/companies.csv'
-- Ejemplo en Windows: 'C:\\ruta\\etl_project\\data\\companies.csv'

COPY companies(company_id, company_name)

FROM '/home/robert/Documentos/Trabajo/Proyecto1/data/companies.csv'
DELIMITER ',' CSV HEADER;

COPY charges(id, company_id, amount, status, created_at, updated_at)

FROM '/home/robert/Documentos/Trabajo/Proyecto1/data/charges.csv'
DELIMITER ',' CSV HEADER;

-- ================================
-- CREACIÓN DE VISTA ANALÍTICA
-- ================================
CREATE OR REPLACE VIEW daily_company_totals AS
SELECT 
    c.company_name,
    DATE(ch.created_at) AS transaction_date,
    SUM(ch.amount) AS total_amount
FROM charges ch
JOIN companies c ON ch.company_id = c.company_id
WHERE ch.status = 'paid'
GROUP BY c.company_name, DATE(ch.created_at)
ORDER BY transaction_date, company_name;

