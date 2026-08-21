# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class rag_pos_don_credit(models.Model):
#     _name = 'rag_pos_don_credit.rag_pos_don_credit'
#     _description = 'rag_pos_don_credit.rag_pos_don_credit'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

