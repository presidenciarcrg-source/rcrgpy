"""
seed_data.py — Datos iniciales del RCRG
"""
from datetime import date

def seed(db):
    from app import Regatta, News, SiteContent, Sponsor, GalleryImage, BoardMember

    if Regatta.query.count() > 0:
        return  # ya sembrado

    # ─── REGATTAS 2026 ────────────────────────────────────────────────
    regattas_2026 = [
        Regatta(name='Liga de Cruceros Ría de Arousa 2026', date=date(2026,3,28),
            description='Liga de Cruceros organizada junto a los Clubes: AROUSA NORTE, Club Náutico Rianxo, C.N. Deportivo Riveira.',
            image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/mp/public/69836ee0d4ff4ce38d6767dd/214326673_Liga2026.png',
            registration_url='https://escora.rfgvela.es/regatta/liga_arousa_2026',
            results_url='https://escora.rfgvela.es/regatta/liga_arousa_2026',
            year=2026, active=True, disputed=True),
        Regatta(name='XXX Trofeo Almirante Rodríguez-Toubes', date=date(2026,5,16), date_end=date(2026,5,17),
            description='Puntuable para la Copa Galicia. Organizada junto a la Comisión Naval de Regatas de la Escuela Naval Militar de Marín.',
            image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/mp/public/69836ee0d4ff4ce38d6767dd/b3a68a365_Toub26.png',
            year=2026, active=True, disputed=False),
        Regatta(name='IV Trofeo Santa Rita de Cruceros', date=date(2026,5,23),
            description='Regata local organizada por las fiestas de Santa Rita.',
            year=2026, active=True, disputed=False),
        Regatta(name='Liga Snipe Hotel Vilagarcía', date=date(2026,6,20), date_end=date(2026,10,17),
            description='20 DE JUNIO / 11 DE JULIO / 12 DE SEPTIEMBRE / 17 DE OCTUBRE. Promocionado por Hotel Vilagarcía.',
            image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/mp/public/69836ee0d4ff4ce38d6767dd/3740aa155_Capturadepantalla2026-03-18122859.jpg',
            registration_url='https://escora.rfgvela.es/regatta/liga-snipe-hotel-vilagarcia-2026',
            year=2026, active=True, disputed=False),
        Regatta(name='LVIII Regata San Roque de Snipe. XIV Trofeo Ramiro Carregal', date=date(2026,8,22), date_end=date(2026,8,23),
            description='Regata Clasificatoria para el Circuito Gallego.',
            registration_url='https://escora.rfgvela.es/regatta/2893146289873',
            year=2026, active=True, disputed=False),
    ]

    # ─── REGATTAS 2025 ────────────────────────────────────────────────
    regattas_2025 = [
        Regatta(name='Liga de Cruceros Ría de Arousa 2025', date=date(2025,4,5),
            description='Organizamos la regata del 5 de abril con la entrega de trofeos en la Sede del Club.',
            results_url='https://escora.rfgvela.es/regatta/liga_arousa_2025',
            year=2025, active=True, disputed=True),
        Regatta(name='XXIX Regata Almirante Rodríguez-Toubes', date=date(2025,5,17), date_end=date(2025,5,18),
            description='La Regata de cruceros Almirante Rodríguez-Toubes se organiza junto a la Escuela Naval de Marín desde 1997.',
            image_url='https://qtrypzzcjebvfcihiynt.supabase.co/storage/v1/object/public/base44-prod/public/69836ee0d4ff4ce38d6767dd/ff4b57094_toubes25.jpg',
            results_url='https://escora.rfgvela.es/regata/xxix-trofeo-almirante-rodriguez-toubes',
            year=2025, active=True, disputed=True),
        Regatta(name='III Regata Trofeo Santa Rita 2025', date=date(2025,5,24),
            description='Nuestro III Trofeo Santa Rita para la clase cruceros.',
            image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/mp/public/69836ee0d4ff4ce38d6767dd/727538a2b_76faa5738_rita2025.jpg',
            results_url='https://escora.rfgvela.es/regatta/regata-trofeo-santarita-2025',
            year=2025, active=True, disputed=True),
        Regatta(name='LVII Regata San Roque – XIII Trofeo Ramiro Carregal', date=date(2025,8,24), date_end=date(2025,8,25),
            description='Trofeo para la clase Snipe que se celebra desde 1968.',
            image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/mp/public/69836ee0d4ff4ce38d6767dd/6c25db5da_lonarealclubregatasanroque2025.jpg',
            results_url='https://escora.rfgvela.es/regatta/trofeo-san-roque-2025',
            year=2025, active=True, disputed=True),
    ]

    for r in regattas_2026 + regattas_2025:
        db.session.add(r)

    # ─── NEWS ─────────────────────────────────────────────────────────
    news_items = [
        News(title='ENTREGA DE TROFEOS LIGA DE CRUCEROS RÍA DE AROUSA 2026',
            content='El sábado 28 de marzo organizamos la última regata de la Liga y se realizó la entrega de trofeos en la sede del RCRG.',
            image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/mp/public/69836ee0d4ff4ce38d6767dd/3c5a6832a_001.jpg',
            published=True, publish_date=date(2026,3,29)),
        News(title='EL RCRG EN LA GALA DA VELA GALEGA 2025',
            content='Miembros de la Junta Directiva del Club asistieron a la Gala de la Vela Gallega. Aquí junto al Presidente de la federación D. Manuel Villaverde.',
            image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/mp/public/69836ee0d4ff4ce38d6767dd/7e136a643_002.jpg',
            published=True, publish_date=date(2026,3,28)),
        News(title='LACÓN CON GRELOS POR CARNAVAL',
            content='Reunión de socios por Carnaval con la tradicional "Laconada".',
            image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/public/69836ee0d4ff4ce38d6767dd/c59e307cc_IMG-20260217-WA0012.jpg',
            published=True, publish_date=date(2026,2,18)),
        News(title='CONVENIO CON EL CENTRO GALLEGO DE VELA',
            content='Como otros años, hemos renovado el convenio con el CGV de Vilagarcía, mediante el cual los socios e hijos de socios se pueden beneficiar de un descuento en las tarifas oficiales del centro.',
            image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/public/69836ee0d4ff4ce38d6767dd/d45b042e8_Realfederaciongallegavela.png',
            published=True, publish_date=date(2026,2,9)),
        News(title='PRIMER AFTERNOON TEA EN EL CLUB',
            content='En enero celebramos nuestro primer "Afternoon Tea". Os avisaremos del próximo para que no os lo podáis perder.',
            image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/public/69836ee0d4ff4ce38d6767dd/9345cd486_AE11C4F1_205640.jpg',
            published=True, publish_date=date(2026,1,10)),
    ]
    for n in news_items:
        db.session.add(n)

    # ─── SPONSORS ─────────────────────────────────────────────────────
    sponsors = [
        Sponsor(name='FRINSA', image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/public/69836ee0d4ff4ce38d6767dd/7674289eb_logo-frinsa.png', order=1),
        Sponsor(name='Real Federación Gallega de Vela', image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/public/69836ee0d4ff4ce38d6767dd/d5766f864_FEDERACION-GALLEGA-DE-VELA-LOGO-01.jpg', order=2),
        Sponsor(name='Brandia', image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/public/69836ee0d4ff4ce38d6767dd/cad26a05d_brandia.jpg', order=3),
        Sponsor(name='Gadis', image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/public/69836ee0d4ff4ce38d6767dd/e7c8f5bf7_Gadissvg.png', order=4),
        Sponsor(name='Diputación de Pontevedra', image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/public/69836ee0d4ff4ce38d6767dd/82be17348_primario_negativo_horizontal.png', order=5),
        Sponsor(name='Abanca', image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/public/69836ee0d4ff4ce38d6767dd/c0ec253fb_logo-abanca.jpg', order=6),
        Sponsor(name='Concello Vilagarcía', image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/public/69836ee0d4ff4ce38d6767dd/d6c4d4cd8_concello.jpg', order=7),
        Sponsor(name='Xuntos Seguros', image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/public/69836ee0d4ff4ce38d6767dd/76e8c1a6c_xuntos.png', order=8),
        Sponsor(name='Xunta de Galicia', image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/public/69836ee0d4ff4ce38d6767dd/b6eda3b1f_xunta.png', order=9),
    ]
    for s in sponsors:
        db.session.add(s)

    # ─── GALLERY ──────────────────────────────────────────────────────
    gallery_items = [
        GalleryImage(title='Años 1920', category='historia', image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/public/69836ee0d4ff4ce38d6767dd/c1722692f_098.jpg', description='Foto antigua de socios del Club', order=0),
        GalleryImage(title='Entrega de trofeos Santa Rita', category='santa_rita', image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/public/69836ee0d4ff4ce38d6767dd/16e6faeb1_1000192362.jpg', description='Fixius ganador del Trofeo', order=1),
        GalleryImage(title='Celebración en el Club', category='santa_rita', image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/public/69836ee0d4ff4ce38d6767dd/241b8ce03_1000192361.jpg', order=2),
        GalleryImage(title='Campo de Regatas', category='san_roque', image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/public/69836ee0d4ff4ce38d6767dd/2e76450e4_img26.jpg', description='Campo de Regatas frente a Vilagarcía', order=3),
        GalleryImage(title='Entrega de Trofeos San Roque', category='san_roque', image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/public/69836ee0d4ff4ce38d6767dd/e842fbd6b_img25.jpg', description='D. Ramiro Carregal en la entrega de trofeos', order=4),
        GalleryImage(title='Presentación Rodríguez-Toubes', category='rodriguez_toubes', image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/public/69836ee0d4ff4ce38d6767dd/62b565421_img17.jpg', description='Acto de presentación a los medios', order=5),
        GalleryImage(title='Entrega de trofeos Rodríguez-Toubes', category='rodriguez_toubes', image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/public/69836ee0d4ff4ce38d6767dd/30ac446bb_img15.jpg', description='Entrega en la Escuela Naval Militar de Marín', order=6),
        GalleryImage(title='Con el Almirante Rodríguez-Toubes', category='rodriguez_toubes', image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/public/69836ee0d4ff4ce38d6767dd/a2fdfbee7_img14.jpg', order=7),
        GalleryImage(title='Llegada de la Regata', category='rodriguez_toubes', image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/public/69836ee0d4ff4ce38d6767dd/e3c39c8fc_img07.jpg', order=8),
        GalleryImage(title='Campeones San Roque', category='san_roque', image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/public/69836ee0d4ff4ce38d6767dd/8c47ab27e_Capturasanroque23.JPG', description='Martin Bermudez & Angela Pumariega', order=9),
        GalleryImage(title='Presentación con trofeo', category='rodriguez_toubes', image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/public/69836ee0d4ff4ce38d6767dd/14bc1fd88_Presidente-y-Comandante-con-el-trofeo-2.jpg', order=10),
        GalleryImage(title='Velero Escuela Naval', category='rodriguez_toubes', image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/public/69836ee0d4ff4ce38d6767dd/92e68dd7c_113138.jpg', order=11),
        GalleryImage(title='Socios del Club', category='club', image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/public/69836ee0d4ff4ce38d6767dd/64642c510_Mozosysocios.jpg', description='Con los Mozos de Arousa', order=12),
        GalleryImage(title='Junta Directiva 1921', category='historia', image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/public/69836ee0d4ff4ce38d6767dd/97d2774ef_JUNTA1921.jpg', order=13),
        GalleryImage(title='Junta 2002', category='historia', image_url='https://base44.app/api/apps/69836ee0d4ff4ce38d6767dd/files/public/69836ee0d4ff4ce38d6767dd/53a1bc1f9_JUNTA2002.jpg', order=14),
    ]
    for g in gallery_items:
        db.session.add(g)

    # ─── SITE CONTENT ─────────────────────────────────────────────────
    convenios_content = """Durante todos estos años el RCRG se ha relacionado con numerosos Clubs nacionales e internacionales.
Club de Mar Almería|https://clubdemaralmeria.es/
Real Club Náutico Arrecife (Lanzarote)|https://rcna.es/
Real Club Náutico Castellón|https://www.rcncastellon.es/
Club Náutico Castilla (Madrid)|https://rfev.es/clubes/club-nautico-castilla/
Club Nàutic Ciutadella (Menorca)|https://cnciutadella.com/es/
Real Club Náutico de Estepona (Málaga)|https://rcne.es/
Club Financiero Génova (Madrid)|https://www.clubfinancierogenova.com/
Club Nàutic El Masnou (Barcelona)|https://nauticmasnou.com/es/
Real Club Marítimo de Melilla|https://www.realclubmaritimomelilla.es/clmar/
Club Marítimo de Panxón (Nigrán)|https://cmpanxon.es/
Club Náutico Sevilla|https://clubnauticosevilla.com/
Real Club Náutico Torrevieja (Alicante)|https://www.rcnt.com/
Club Náutico de Vitoria|https://cnvitoria.com/
Real Club Marítimo del Abra / Real Sporting Club|https://www.rcmarsc.es/
Real Club de Mar de Aguete (Marín)|https://www.rcmaraguete.com/
Real Club de Regatas de Alicante|https://rcra.es/
Reial Club Marítim de Barcelona|https://www.maritimbarcelona.org/
Real Club Náutico de Barcelona|https://www.rcnb.com/
Real Club Náutico de Cádiz|https://www.rcncadiz.com/
Real Club de Regatas de Cartagena|https://clubregatascartagena.es/
Real Club Náutico La Coruña|https://rcncoruna.com/
Real Club Náutico La línea de la Concepción|https://www.rcnlalinea.es/
Real Club Mediterráneo (Málaga)|https://realclubmediterraneo.com/
Real Club Náutico de Gran Canaria|https://www.rcngc.com/
Real Club Náutico de Palma|https://www.rcnp.es/
Real Club Náutico el Puerto de Santa María|https://rcnpsm.es/
Real Club Náutico de Salinas (Asturias)|https://www.rcnauticosalinas.es/
Real Club Náutico de San Sebastián|https://www.rcnss.com/
Real Club Marítimo de Marbella|https://realclubmaritimodemarbella.com/
Reial Club Náutic de Tarragona|https://www.rcntarragona.org/
Real Club Náutico de Vigo|https://rcnauticovigo.com/
Real Liga Naval Española|https://www.realliganaval.com/
Real Club Náutico de Tenerife|https://rcnt.es/
Real Club Astur de Regatas (Gijón)|https://rcar.es/
Clube Náutico Deportivo de Riveira|https://www.nauticoriveira.com/
Club de Mar - Mallorca|https://www.clubdemar-mallorca.com/
Clube Naval de Cascais (Portugal)|https://www.cncascais.com/
Associaçao Naval de Lisboa (Portugal)|https://anl.pt/
Iate Clube Quinta do Lorde (Madeira)|https://quintadolorde.pt/
Clube de Vela Atlantico (Portugal)|https://clubevelaatlantico.pt/
Yate Clube de Porto (Portugal)|https://ycporto.pt/
Royal Cork Yacht Club (Reino Unido)|https://www.royalcork.com/
Yacht Club Como (Italia)|https://www.yachtclubcomo.com/"""

    db.session.add(SiteContent(
        section='convenios', title='Convenios de Reciprocidad',
        content=convenios_content, order=7
    ))

    # ─── BOARD MEMBERS ────────────────────────────────────────────────
    board = [
        BoardMember(name='Wenceslao González-Garra', position='Presidente', email='presidente@rcrgalicia.com', order=1),
        BoardMember(name='Fernando Sánchez de Diego', position='Vicepresidente', email='vicepresidente@rcrgalicia.com', order=2),
        BoardMember(name='Secretario', position='Secretario', email='secretario@rcrgalicia.com', order=3),
        BoardMember(name='Tesorero', position='Tesorero', email='tesorero@rcrgalicia.com', order=4),
        BoardMember(name='Comodoro', position='Comodoro', email='comodoro@rcrgalicia.com', order=5),
        BoardMember(name='Dirección de Eventos', position='Dirección de Eventos', email='direccioneventos@rcrgalicia.com', order=6),
        BoardMember(name='Vocal Jurídico', position='Vocal Jurídico', email='vocaljuridico@rcrgalicia.com', order=7),
    ]
    for b in board:
        db.session.add(b)

    db.session.commit()
    print("✅ Base de datos sembrada correctamente.")
