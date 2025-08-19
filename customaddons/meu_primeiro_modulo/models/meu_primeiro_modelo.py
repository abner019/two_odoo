from odoo import models, fields # type: ignore

class MeuPrimeiroModelo(models.Model):
    _name = 'meu.primeiro.modelo'
    _description = "meu primeiro modelo criado no Odoo"
    
    meu_primeiro_modelo = fields.Integer(string="Numero Inteiro")