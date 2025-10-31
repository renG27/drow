{
    'name': 'Dynamic Row Number (AUTO V5 - XML Fixed)',
    'version': '16.0.1.0.5', # Naik versi lagi
    'summary': 'OTOMATIS menambahkan nomor baris via XML Patch. (V5 Fixed)',
    'category': 'Tools',
    'author': 'Synodica & Gemini',
    'depends': [
        'web',
        'account',      # <-- Patch untuk Account
        'purchase',     # <-- Patch untuk Purchase
        'hr_expense',   # <-- Patch untuk Expense
        # 'mrp' kita HAPUS dari sini
    ],
    'data': [],
    'assets': {
        'web.assets_backend': [
            'dynamic_row_number/static/src/xml/patches.xml',
            'dynamic_row_number/static/src/scss/row_number.scss',
        ],
    },
    'license': 'LGPL-3',
    'installable': True,
    'application': True,
}