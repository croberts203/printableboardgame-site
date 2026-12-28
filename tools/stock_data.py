# Card stock you can print our games on, with where to buy it. Used by paper.html and the app's Paper tab.
# Only poker-size stock (2.5 x 3.5 in), the size of our cards. Each entry is one sheet layout; several papers can share it.
# status: 'now' = our files already print on it; 'soon' = layout coming with new print files.
STOCK = [
 dict(name='Any cardstock, 65 to 110 lb', layout='9 cards a sheet, with cut lines', status='now',
      note='Works with every game today. Cut with scissors or a paper trimmer.',
      links=[('Amazon, white cardstock', 'https://www.amazon.com/s?k=white+cardstock+110+lb+8.5+x+11&tag=cdrstudios-20'),
             ('Amazon, paper trimmers', 'https://www.amazon.com/s?k=paper+trimmer+12+inch&tag=cdrstudios-20')]),
 dict(name='Desktop Publishing Supplies Printable Playing Card Paper', layout='6 cards a sheet, microperforated', status='soon',
      note='Pop the cards out, no cutting. Comes in 65 lb white, heavier 80 lb white and 80 lb linen. All three share one layout.',
      links=[('Amazon, 65 lb white', 'https://www.amazon.com/White-Printable-Playing-Card-Paper/dp/B0D6T9MYP9?tag=cdrstudios-20'),
             ('Amazon, 80 lb linen', 'https://www.amazon.com/Linen-Textured-Printable-Playing-Paper/dp/B0D6TR8TK7?tag=cdrstudios-20'),
             ('Desktop Supplies, 80 lb white', 'https://www.desktopsupplies.com/products/6up-playing-cards-80lb-cover-3-5-x-2-5')]),
 dict(name='MCG Paper Printable Blank Playing Cards', layout='6 cards a sheet, microperforated', status='soon',
      note='Heavy cover stock, printable on both sides. Its margins differ from other 6-card sheets, so it gets its own file.',
      links=[('MCG Paper', 'https://mcgpaper.com/products/playing-cards-for-inkjet-or-laser-printers')]),
 dict(name='Avery 2.5" x 3.5" Cards, square corners (95272)', layout='Microperforated, Avery template 95272', status='soon',
      note='Sold at office stores in white, ivory and kraft, matte or glossy. Sure Feed sheets for fewer jams.',
      links=[('Staples', 'https://www.staples.com/avery-business-cards-2-5-x-3-5-matte-white-150-pack-95272/product_24670323'),
             ('Quill', 'https://www.quill.com/avery-business-cards-25-x-35-matte-white-60-pack-95272/cbs/55511966.html'),
             ('Target', 'https://www.target.com/p/-/A-1002438621')]),
 dict(name='Avery 2.5" x 3.5" Cards, rounded corners (95328)', layout='Microperforated, Avery template 95328', status='soon',
      note='Rounded corners like real playing cards. White, ivory or kraft brown.',
      links=[('Staples', 'https://www.staples.com/avery-business-cards-2-1-2-x-3-1-2-matte-white-150-pack-95328/product_24670367'),
             ('Target, kraft brown', 'https://www.target.com/p/-/A-1002753907')]),
 dict(name='VZCPYTPM Printable Index Cards 2.5" x 3.5"', layout='Perforated, easy tear', status='soon',
      note='A big 450-card pack for the price.',
      links=[('Amazon', 'https://www.amazon.com/dp/B0FVLQ377W?tag=cdrstudios-20')]),
]
