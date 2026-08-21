# -*- coding: utf-8 -*-
# from odoo import http


# class RagPosDonCredit(http.Controller):
#     @http.route('/rag_pos_don_credit/rag_pos_don_credit', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/rag_pos_don_credit/rag_pos_don_credit/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('rag_pos_don_credit.listing', {
#             'root': '/rag_pos_don_credit/rag_pos_don_credit',
#             'objects': http.request.env['rag_pos_don_credit.rag_pos_don_credit'].search([]),
#         })

#     @http.route('/rag_pos_don_credit/rag_pos_don_credit/objects/<model("rag_pos_don_credit.rag_pos_don_credit"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('rag_pos_don_credit.object', {
#             'object': obj
#         })

