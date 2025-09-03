-- Creación de esquema en PostgreSQL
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

