# Arquivo: models.py
# Este arquivo define os modelos de dados para a aplicação, incluindo a classe Conta que representa uma conta bancária, bem como os enums Bancos e Status para representar os bancos disponíveis e o status da conta, respectivamente.
from sqlmodels import Model, Field, SQLModel, create_engine
# Importação da classe Enum do módulo enum para criar enums personalizados
from enum import Enum

# Definição do enum Bancos para representar os bancos disponíveis
class Bancos(Enum):
    '''
    Enum para representar os bancos disponíveis.
    '''
    BANCO_DO_BRASIL = "Banco do Brasil"
    ITAU = "Itaú"
    BRADESCO = "Bradesco"
    SANTANDER = "Santander"
    CAIXA_ECONOMICA = "Caixa Econômica Federal"

# Definição do enum Status para representar o status da conta
class Status(Enum):
    '''
    Enum para representar o status da conta.
    '''
    ATIVO = "Ativo"
    INATIVO = "Inativo"

# Definição da classe Conta que representa uma conta bancária
class Conta(SQLModel, table=True):
    '''
    Classe que representa uma conta bancária.'''

    # Definição dos campos da tabela Conta
    id: int = Field(default=None, primary_key=True)
    valor: float
    banco: Bancos = Field(default=Bancos.BANCO_DO_BRASIL)
    status: Status = Field(default=Status.ATIVO)


# Configuração do banco de dados SQLite
sqlite_file_name = "database.db"
# Criação da URL de conexão para o banco de dados SQLite
sqlite_url = f"sqlite:///{sqlite_file_name}"
# Criação do engine de conexão com o banco de dados SQLite
engine = create_engine(sqlite_url, echo=True)
