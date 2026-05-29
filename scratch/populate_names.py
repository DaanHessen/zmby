import os
import sqlite3

def get_names_data():
    # Curated names for 18 cultural/linguistic regions.
    # Each region has first_male, first_female, middle_male, middle_female, last_names.
    data = {}

    # 1. ANGLOSPHERE (US, GB, CA, AU, NZ, IE, etc.)
    data['anglosphere'] = {
        'first_male': "James,John,Robert,Michael,William,David,Richard,Joseph,Thomas,Charles,Christopher,Daniel,Matthew,Anthony,Mark,Donald,Steven,Paul,Andrew,Joshua,Kenneth,Kevin,Brian,George,Edward,Ronald,Timothy,Jason,Jeffrey,Ryan,Jacob,Gary,Nicholas,Eric,Jonathan,Stephen,Larry,Justin,Scott,Brandon,Benjamin,Samuel,Gregory,Alexander,Frank,Patrick,Raymond,Jack,Dennis,Jerry",
        'first_female': "Mary,Patricia,Jennifer,Elizabeth,Linda,Barbara,Susan,Jessica,Sarah,Karen,Nancy,Lisa,Betty,Margaret,Sandra,Ashley,Kimberly,Emily,Donna,Michelle,Carol,Amanda,Dorothy,Melissa,Deborah,Stephanie,Rebecca,Sharon,Laura,Cynthia,Kathleen,Amy,Shirley,Angela,Helen,Anna,Brenda,Pamela,Nicole,Samantha,Katherine,Emma,Ruth,Christine,Catherine,Debra,Rachel,Carolyn,Janet,Virginia",
        'middle_male': "Alan,Arthur,Bernard,Carl,Douglas,Francis,Gerald,Harold,Keith,Lawrence,Philip,Ralph,Roy,Walter,Albert,Bruce,Craig,Dale,Ernest,Gary,Howard,Lee,Louis,Martin,Paul,Peter,Raymond,Roy,Wayne,Alexander,Allen,Benjamin,Christian,Daniel,Edward,James,Joseph,Michael,Matthew,Robert,Thomas,William,David,John,Patrick,Christopher,Lee,Scott,Anthony,Eugene",
        'middle_female': "Ann,Marie,Lynn,May,Rose,Grace,Elizabeth,Jane,Louise,Anne,Jean,Lee,Marie,Kay,Faye,Hope,Faith,Joy,Claire,Dawn,Gail,Pearl,Ruby,Ruth,Alice,Catherine,Frances,Helen,Irene,Joan,Margaret,Patricia,Rose,Sue,Ellen,Carol,Elaine,Joanne,Renee,Michelle,Nicole,Ashley,Emily,Sarah,Sophia,Olivia,Ava,Isabella,Mia,Charlotte",
        'last': "Smith,Johnson,Williams,Brown,Jones,Miller,Davis,Garcia,Rodriguez,Wilson,Martinez,Anderson,Taylor,Thomas,Hernandez,Moore,Martin,Jackson,Thompson,White,Lopez,Lee,Gonzalez,Harris,Clark,Lewis,Robinson,Walker,Perez,Hall,Young,Allen,Sanchez,Wright,King,Scott,Green,Baker,Adams,Nelson,Hill,Ramirez,Campbell,Mitchell,Roberts,Carter,Phillips,Evans,Turner,Torres,Parker,Collins,Edwards,Stewart,Morris,Nguyen,Murphy,Rivera,Cook,Rogers,Morgan,Peterson,Cooper,Reed,Bailey,Bell,Gomez,Kelly,Howard,Ward,Cox,Diaz,Richardson,Wood,Watson,Brooks,Bennett,Gray,James,Reyes,Cruz,Hughes,Price,Myers,Long,Foster,Sanders,Ross,Morales,Powell,Sullivan,Russell,Ortiz,Jenkins,Gutierrez,Perry,Butler,Barnes,Fisher,Hunter,Webb"
    }

    # 2. GERMANIC (DE, AT, CH, LI)
    data['germanic'] = {
        'first_male': "Ben,Jonas,Leon,Elias,Finn,Noah,Luis,Lukas,Felix,Maximilian,Henry,Emil,Jakob,Moritz,Anton,Niklas,Julian,David,Paul,Alexander,Maxim,Leo,Liam,Matteo,Benjamin,Philipp,Simon,Luka,Jan,Tim,Michael,Andreas,Thomas,Stefan,Christian,Martin,Frank,Jürgen,Dieter,Hans,Wolfgang,Werner,Klaus,Manfred,Helmut,Gerhard,Walter,Rolf,Uwe,Heinz",
        'first_female': "Emma,Mia,Sophia,Hannah,Emilia,Lina,Anna,Marie,Clara,Mila,Nele,Ida,Ella,Leni,Lia,Mathilda,Frieda,Lara,Greta,Luisa,Leonie,Lena,Sarah,Laura,Lisa,Katharina,Stefanie,Monika,Sabine,Renate,Helga,Gisela,Ingrid,Ursula,Brigitte,Karin,Erika,Christa,Hannelore,Jutta,Ute,Ilse,Anneliese,Margarethe,Ruth,Maria,Hildegard,Gerda,Elfriede,Waltraud",
        'middle_male': "Alexander,Maximilian,Paul,Johannes,Christian,Michael,Andreas,Thomas,Peter,Hans,Dieter,Klaus,Heinrich,Friedrich,Wilhelm,Karl,Ludwig,Franz,Josef,Anton,Moritz,Julius,Jakob,Felix,David,Simon,Philipp,Sebastian,Niklas,Julian,Konrad,Georg,Werner,Walter,Gerhard,Wolfgang,Helmut,Heinz,Manfred,Rolf,Uwe,Frank,Stefan,Martin,Jürgen,Dieter,Heinz,Jonas,Elias,Noah",
        'middle_female': "Marie,Sophie,Elisabeth,Maria,Katharina,Theresa,Charlotte,Luise,Amalie,Margarethe,Anna,Helena,Johanna,Christiana,Sabine,Monika,Renate,Brigitte,Karin,Ingrid,Ursula,Gisela,Helga,Erika,Hannelore,Christa,Jutta,Ute,Gertrud,Hildegard,Elfriede,Gerda,Waltraud,Anneliese,Ilse,Ruth,Greta,Frieda,Mathilda,Clara,Emilia,Lina,Hannah,Sophia,Mia,Emma,Lara,Lena,Leonie,Laura",
        'last': "Müller,Schmidt,Schneider,Fischer,Weber,Meyer,Wagner,Becker,Schulz,Hoffmann,Schäfer,Koch,Bauer,Richter,Klein,Wolf,Schröder,Neumann,Schwarz,Zimmermann,Braun,Krüger,Hofmann,Hartmann,Lange,Schmitt,Werner,Schmitz,Krause,Meier,Schmid,Lehmann,Weber,Maier,Köhler,Herrmann,Walter,König,Mayer,Huber,Kaiser,Fuchs,Peters,Scholz,Weiß,Stein,Berger,Dietrich,Lang,Brandt,Schreiber,Schuster,Ludwig,Franke,Winter,Schumacher,Vogt,Roth,Beck,Haas,Hartmann,Kraus,Zimmer,Sommer,Schilling,Vogel,Brandt,Frank,Eberhardt,Graf,Kühn,Wenzel,Pohl,Sartorius,Brunner,Lenz,Preuss,Schulte,Baier,Adler,Brosch,Harder,Bode,Kruse,Ostermann,Köster,Zander,Niemann,Kroll,Dittrich,Woll,Heinemann,Kuhn,Gross,Giese,Sauer,Schrader,Bohm,Rahn,Kramer,Hahn"
    }

    # 3. DUTCH (NL, AW, CW, SX, BQ)
    data['dutch'] = {
        'first_male': "Daan,Sem,Lucas,Milan,Luuk,Levi,Jesse,Finn,Thomas,Ruben,Bram,Lars,Thijs,Julian,Sven,Tijn,Mats,Stijn,Tim,Gijs,Max,Mees,Teun,Sam,Pim,Job,Klaas,Jan,Piet,Henk,Willem,Gerrit,Cornelis,Johannes,Hendrik,Pieter,Jacob,Dirk,Adriaan,Maarten,Floris,Joris,Stefan,Nick,Bas,Roy,Mark,Jelle,Roel,Koen",
        'first_female': "Emma,Sophie,Julia,Anna,Tess,Sara,Zoe,Mila,Nora,Eva,Lotte,Maud,Fleur,Lynn,Fenna,Lieke,Noa,Anouk,Isa,Evi,Sanne,Lara,Milou,Elin,Luna,Yara,Roos,Olivia,Sarah,Amber,Iris,Feline,Loes,Maria,Johanna,Elisabeth,Cornelia,Hendrika,Grietje,Catharina,Antonia,Jacoba,Geertruida,Helena,Dora,Bente,Britt,Femke,Floor,Sanne",
        'middle_male': "Johannes,Hendrik,Pieter,Jan,Cornelis,Adriaan,Willem,Gerrit,Jacob,Dirk,Anton,Gerard,Bernard,Karel,Frans,Albert,Robert,Martin,Lucas,Thomas,Simon,Matthijs,Floris,Stefan,David,Arthur,Jules,Olivier,Alexander,Victor,Leo,Max,Paul,Emiel,Casper,Daan,Sven,Bram,Ruben,Luuk,Lars,Thijs,Julian,Stijn,Sem,Finn,Mats,Gijs,Teun,Pim",
        'middle_female': "Maria,Johanna,Elisabeth,Anna,Cornelia,Hendrika,Grietje,Catharina,Antonia,Jacoba,Geertruida,Helena,Margaretha,Adriana,Wilhelmina,Christina,Beatrix,Sophie,Emma,Julia,Sara,Eva,Lotte,Maud,Fleur,Anouk,Sanne,Iris,Roos,Bente,Femke,Floor,Luna,Yara,Olivia,Lynn,Evi,Lieke,Tess,Mila,Nora,Zoe,Isa,Elin,Lara,Milou,Amber,Britt,Loes,Dora",
        'last': "de Jong,Jansen,de Vries,van de Berg,van Dijk,Bakker,Janssen,Visser,Smit,Meijer,de Boer,Mulder,de Groot,Bos,Vos,Peters,Hendriks,van Leeuwen,Dekker,Brouwer,de Wit,Dijkstra,Smits,de Graaf,van der Meer,van der Linden,Kok,Ruiter,Veenstra,Jacobs,de Koning,van Vliet,van de Ven,Hoekstra,Maas,van den Brink,Schouten,van Dam,de Bruijn,Vermeulen,Kramer,de Vos,Klaasen,van de Broek,van der Heijden,van der Wal,van der Werf,Meyer,van Loon,Smeets,van den Bosch,Hermans,Wolters,van Deursen,van der Aa,van de Kerkhof,Verhoeven,van den Heuvel,Willems,Gerritsen,Kuipers,Beckers,Timmermans,Driessen,Stevens,Scholten,Martens,Verbeek,Sande,van der Sande,Sanders,Boers,van Dongen,van Rijn,de Ridder,van de Velde,Vink,Koster,Prins,van der Laan,van Wijk,van Essen,Bosch,Jonker,de Ruiter,van der Kolk,Kool,Post,de Winter,van den Berg,van der Made,van der Ent,van Oosten,van Eck,de Clercq,de Graaff,Schipper,van Doorn,Kloosterman,van Elst"
    }

    # 4. FRENCH (FR, BE, LU, MC, etc.)
    data['french'] = {
        'first_male': "Gabriel,Léo,Raphaël,Arthur,Louis,Lucas,Hugo,Maël,Jules,Noah,Liam,Paul,Mathéo,Sacha,Kaelig,Enzo,Antoine,Thomas,Maxime,Alexandre,Pierre,Nicolas,Julien,Guillaume,Romain,Jean,Michel,Philippe,Alain,Patrick,Christian,Daniel,Bernard,Eric,Christophe,Laurent,Stéphane,Olivier,David,Sébastien,Mathieu,Vincent,François,Marc,Mathis,Clément,Nathan,Mathéo,Lucas,Théo",
        'first_female': "Emma,Jade,Louise,Alice,Chloé,Léna,Léa,Rose,Mya,Manon,Sarah,Inès,Camille,Clara,Eva,Zoé,Marie,Nathalie,Isabelle,Sylvie,Catherine,Françoise,Monique,Martine,Chantal,Nicole,Anne,Christine,Jacqueline,Corinne,Sandrine,Stéphanie,Céline,Aurélie,Emilie,Elodie,Audrey,Julie,Marion,Pauline,Laura,Mathilde,Lucie,Jeanne,Margaux,Anaïs,Océane,Juliette,Charlotte,Louna",
        'middle_male': "Jean,Pierre,Marie,Louis,Joseph,François,Michel,Philippe,André,Paul,Henri,Charles,Georges,Jacques,René,Albert,Antoine,Guillaume,Alexandre,Nicolas,Thomas,Jules,Arthur,Gabriel,Lucas,Hugo,Théo,Maxime,Julien,Romain,Sébastien,David,Mathieu,Vincent,Clément,Laurent,Stéphane,Olivier,Christophe,Eric,Christian,Daniel,Bernard,Patrick,Alain,Gérard,Robert,Guy,Maurice,Marcel",
        'middle_female': "Marie,Jeanne,Françoise,Anne,Louise,Catherine,Elisabeth,Marguerite,Monique,Therese,Madeleine,Germaine,Suzanne,Jacqueline,Yvonne,Marcelle,Georgette,Paulette,Andree,Renee,Nathalie,Isabelle,Sylvie,Martine,Chantal,Nicole,Christine,Corinne,Sandrine,Stéphanie,Céline,Julie,Emilie,Elodie,Laura,Camille,Clara,Eva,Zoé,Chloé,Léna,Léa,Rose,Alice,Juliette,Charlotte,Amelie,Caroline,Sophie,Pauline",
        'last': "Martin,Bernard,Thomas,Petit,Robert,Richard,Durand,Dubois,Moreau,Laurent,Simon,Michel,Lefebvre,Leroy,Roux,David,Bertrand,Morel,Fournier,Girard,Bonnet,Dupont,Lambert,Fontaine,Rousseau,Vincent,Muller,Lefevre,Faure,Andre,Mercier,Blanc,Guerin,Boyer,Garnier,Chevalier,Francois,Legrand,Ruiz,Nicolas,Clement,Gautier,Brun,Charles,Mathieu,Barbier,Lemaire,Masson,Morette,Giraud,Collet,Lefort,Legendre,Lemoine,Loiseau,Lucas,Maire,Marchand,Millet,Monnier,Moulin,Olivier,Pasquier,Payet,Pereira,Perrin,Perrot,Picard,Pichon,Pons,Prevost,Remy,Renard,Renaud,Ribeiro,Riviere,Robin,Roche,Roger,Rollin,Rousselet,Royer,Salmon,Samson,Saunier,Seguin,Sellier,Serre,Tessier,Texier,Thery,Thibault,Toussaint,Traore,Tristan,Vallet,Vasseur,Verdier,Vidal,Guerin,Garnier"
    }

    # 5. SPANISH (ES, MX, AR, CO, CL, PE, VE, etc.)
    data['spanish'] = {
        'first_male': "Santiago,Mateo,Matías,Sebastian,Diego,Nicolás,Samuel,Alejandro,Daniel,Alexander,Joaquín,Gabriel,Emiliano,Lucas,Juan,David,Andrés,Felipe,Ignacio,Leonardo,Benjamín,Francisco,José,Carlos,Luis,Manuel,Jorge,Antonio,Miguel,Pedro,Fernando,Javier,Raúl,Ricardo,Roberto,Eduardo,Héctor,Oscar,Hugo,Rubén,Julio,César,Adolfo,Enrique,Jaime,Alberto,Marcos,Gustavo,Ramón,Tomás",
        'first_female': "Sofía,Isabella,Camila,Valentina,Mariana,Gabriela,Daniela,Valeria,Lucía,Natalia,Martina,Elena,Catalina,Andrea,María,Ana,Juana,Carmen,Josefa,Francisca,Isabel,Paula,Laura,Sara,Clara,Marta,Pilar,Teresa,Dolores,Mercedes,Rosario,Montserrat,Beatriz,Alicia,Rosa,Luisa,Patricia,Silvia,Monica,Sandra,Beatriz,Adriana,Gloria,Raquel,Alejandra,Gabriela,Leticia,Verónica,Yolanda,Julia",
        'middle_male': "José,María,Antonio,Manuel,Francisco,Juan,Luis,Carlos,Miguel,Ángel,Pedro,Jesús,David,Javier,Daniel,Alejandro,Rafael,Fernando,Ramón,Vicente,Andrés,Ignacio,Felipe,Eduardo,Roberto,Ricardo,Jorge,Alberto,Santiago,Mateo,Matías,Sebastian,Diego,Nicolás,Samuel,Joaquín,Gabriel,Emiliano,Lucas,Leonardo,Benjamín,Tomás,Raúl,Hugo,Oscar,Enrique,Julio,César,Marcos,Gustavo",
        'middle_female': "María,Ana,Carmen,Josefa,Isabel,Francisca,Dolores,Teresa,Pilar,Antonia,Lucía,Elena,Catalina,Juana,Beatriz,Alicia,Rosa,Luisa,Patricia,Silvia,Marta,Rosario,Mercedes,Montserrat,Sofía,Isabella,Camila,Valentina,Mariana,Gabriela,Daniela,Valeria,Martina,Laura,Sara,Paula,Raquel,Alejandra,Leticia,Verónica,Yolanda,Julia,Gloria,Adriana,Sandra,Monica,Clara,Beatriz,Inés,Victoria",
        'last': "Garcia,Rodriguez,Gonzalez,Fernandez,Lopez,Martinez,Sanchez,Perez,Gomez,Martin,Diaz,Ruiz,Hernandez,Jimenez,Alvarez,Romero,Muñoz,Alonso,Gutierrez,Navarro,Torres,Dominguez,Vazquez,Ramos,Gil,Ramirez,Serrano,Blanco,Molina,Morales,Suarez,Castro,Ortega,Delgado,Ortiz,Marin,Rubio,Nuñez,Medina,Castillo,Cortes,Guerrero,Pena,Herrera,Asturias,Flores,Delgado,Gimenez,Cano,Prieto,Navas,Caceres,Rondon,Valenzuela,Mendez,Caballero,Salazar,Villanueva,Benitez,Sosa,Acosta,Maldonado,Paredes,Campos,Miranda,Guzman,Soto,Vargas,Valdez,Mendoza,Rojas,Tapia,Cardozo,Duarte,Benitez,Rios,Barrios,Peralta,Vega,Guerrero,Arias,Pinto,Fuentes,Figueroa,Cabrera,Cordova,Coronado,Bravo,Velasquez,Pacheco,Lara,Salas,Cervantes,Gallegos,Escobar,Montoya,Valle,Ortega,Cruz"
    }

    # 6. PORTUGUESE (PT, BR, AO, MZ, CV, GW, TL, ST)
    data['portuguese'] = {
        'first_male': "João,Gabriel,Lucas,Pedro,Matheus,Miguel,Enzo,Arthur,Gustavo,Felipe,Rafael,Daniel,Marcelo,Rodrigo,Bruno,André,Thiago,Vinícius,Alexandre,Luís,António,José,Manuel,Francisco,Carlos,Manuel,Joaquim,Fernando,Rui,Vítor,Paulo,Eduardo,Ricardo,Jorge,Nuno,Miguel,Diogo,Hugo,Tiago,Leonardo,Guilherme,Otávio,Caio,Renan,Fábio,Heitor,Davi,Murilo,Samuel,Vitor",
        'first_female': "Ana,Maria,Julia,Beatriz,Yasmin,Larissa,Letícia,Marina,Isabela,Camila,Carolina,Gabriela,Mariana,Vitória,Sofia,Leonor,Matilde,Beatriz,Carolina,Mariana,Joana,Margarida,Inês,Rita,Sara,Diana,Cláudia,Patrício,Paula,Sandra,Sílvia,Carla,Sónia,Cristina,Teresa,Luísa,Helena,Isabel,Catarina,Alice,Laura,Heloísa,Valentina,Lorena,Giovanna,Lívia,Manuela,Sophia,Bruna,Amanda",
        'middle_male': "de Sousa,da Silva,dos Santos,Ferreira,Pereira,Oliveira,Costa,Rodrigues,Gomes,Pinto,Marques,Alves,Mendes,Cardoso,Teixeira,Ribeiro,Neves,Correia,Duarte,Neto,Junior,Luís,António,José,Manuel,Francisco,Carlos,Joaquim,Fernando,Rui,Vítor,Paulo,Eduardo,Ricardo,Jorge,Nuno,Miguel,Diogo,Hugo,Tiago,João,Gabriel,Lucas,Pedro,Matheus,Arthur,Gustavo,Felipe,Rafael,Daniel",
        'middle_female': "da Silva,dos Santos,Ferreira,Pereira,Oliveira,Costa,Rodrigues,Gomes,Pinto,Marques,Alves,Mendes,Cardoso,Teixeira,Ribeiro,Neves,Correia,Duarte,Ana,Maria,Julia,Beatriz,Isabela,Camila,Carolina,Gabriela,Mariana,Vitória,Sofia,Leonor,Matilde,Joana,Margarida,Inês,Rita,Sara,Diana,Cláudia,Paula,Sandra,Sílvia,Carla,Sónia,Cristina,Teresa,Luísa,Helena,Isabel,Catarina,Alice",
        'last': "Silva,Santos,Ferreira,Pereira,Oliveira,Costa,Rodrigues,Gomes,Pinto,Marques,Alves,Mendes,Cardoso,Teixeira,Ribeiro,Neves,Correia,Duarte,Barbosa,Batista,Pires,Carvalho,Sousa,Martins,Moraes,Machado,Coelho,Moreira,Borges,Melo,Freitas,Carreiro,Teixeira,Pinto,Ramos,Vieira,Rocha,Nascimento,Cavalcanti,Lima,Fonseca,Cunha,Araujo,Soares,Pinheiro,Cardoso,Macedo,Gouveia,Carneiro,Braga,Almeida,Nunes,Machado,Coelho,Moreira,Borges,Melo,Freitas,Vieira,Rocha,Nascimento,Cavalcanti,Lima,Fonseca,Araujo,Soares,Pinheiro,Macedo,Gouveia,Carneiro,Braga,Amaral,Antunes,Assuncao,Azevedo,Barros,Bastos,Brandao,Cabral,Campos,Castro,Chaves,Conceicao,Cruz,Dias,Domingues,Esteves,Figueiredo,Gaspar,Guerreiro,Henriques,Jesus,Lopes,Lourenco,Sampaio,Tavares,Valente,Xavier,Pacheco"
    }

    # 7. ITALIAN (IT, SM, VA)
    data['italian'] = {
        'first_male': "Francesco,Alessandro,Andrea,Lorenzo,Matteo,Gabriele,Mattia,Davide,Riccardo,Tommaso,Giuseppe,Antonio,Giovanni,Luigi,Roberto,Mario,Angelo,Vincenzo,Pietro,Salvatore,Marco,Luca,Stefano,Fabio,Massimo,Paolo,Giorgio,Claudio,Gianluca,Daniele,Federico,Simone,Alessio,Christian,Filippo,Edoardo,Samuele,Leonardo,Diego,Giuseppe,Nicola,Michele,Salvatore,Domenico,Pasquale,Raffaele,Luigi,Carmine,Enzo,Gennaro",
        'first_female': "Sofia,Giulia,Aurora,Giorgia,Emma,Martina,Chiara,Sara,Alice,Ginevra,Maria,Anna,Rosa,Giuseppina,Angela,Giovanna,Francesca,Laura,Elena,Roberta,Paola,Silvia,Cristina,Antonella,Daniela,Barbara,Simona,Stefania,Lucia,Carmela,Teresa,Filomena,Rosaria,Assunta,Caterina,Beatrice,Noemi,Alessia,Elisa,Francesca,Ludovica,Matilde,Margherita,Gaia,Greta,Camilla,Asia,Viola,Elena,Valeria",
        'middle_male': "Maria,Giuseppe,Giovanni,Antonio,Luigi,Pietro,Francesco,Alessandro,Andrea,Lorenzo,Matteo,Gabriele,Mattia,Davide,Riccardo,Tommaso,Angelo,Vincenzo,Salvatore,Marco,Luca,Stefano,Fabio,Massimo,Paolo,Giorgio,Claudio,Gianluca,Daniele,Federico,Simone,Alessio,Christian,Filippo,Edoardo,Samuele,Leonardo,Diego,Nicola,Michele,Domenico,Pasquale,Raffaele,Carmine,Enzo,Gennaro,Roberto,Mario,Carlo,Aldo",
        'middle_female': "Maria,Anna,Rosa,Giuseppina,Angela,Giovanna,Francesca,Lucia,Carmela,Teresa,Filomena,Rosaria,Assunta,Caterina,Sofia,Giulia,Aurora,Emma,Martina,Chiara,Sara,Alice,Ginevra,Laura,Elena,Roberta,Paola,Silvia,Cristina,Antonella,Daniela,Barbara,Simona,Stefania,Beatrice,Noemi,Alessia,Elisa,Ludovica,Matilde,Margherita,Gaia,Greta,Camilla,Asia,Viola,Valeria,Paola,Patrizia,Marina",
        'last': "Rossi,Russo,Ferrari,Esposito,Bianchi,Romano,Colombo,Ricci,Marino,Greco,Bruno,Gallo,Conti,De Luca,Costa,Giordano,Mancini,Rizzo,Lombardi,Moretti,Barbieri,Fontana,Santoro,Mariani,Caruso,Ferraro,Pellegrini,Marchetti,Bellini,Gatti,Villa,Vitale,Silvestri,Napolitano,De Rosa,Piccolo,Gallardo,Leone,Longhi,Rinaldi,Galli,Gentile,Carbone,Palumbo,Sanna,Marra,Fabbri,Monti,Pagano,Riva,Sorrentino,Messina,Orlando,Guerriero,DAngelo,DAmico,Donati,Ruggiero,Amato,Marchetti,Pellegrini,Bernardi,Coppola,De Santis,Gallo,Gatti,Longo,Morelli,Pellegrino,Rizzo,Sanna,Valenti,Verdi,Zanetti,Basile,Caruso,De Luca,Ferri,Lombardi,Marini,Mazza,Pellegrini,Russo,Sanna,Sartori,Testa,Vitali,Adamo,Battaglia,Conte,Fabbri,Galli,Lombardo,Mancini,Neri,Pecoraro,Rinaldi,Sanna,Silvestri,Toscano"
    }

    # 8. ARABIC / ISLAMIC (SA, EG, DZ, MA, AE, IQ, JO, LB, etc.)
    data['arabic'] = {
        'first_male': "Muhammad,Ahmed,Mahmoud,Ali,Omar,Youssef,Ibrahim,Mustafa,Khaled,Tarek,Hassan,Hussein,Abdel,Karim,Yassin,Hamza,Anas,Ziad,Amr,Sherif,Osama,Waleed,Ayman,Rami,Fady,Hady,Bassem,Sameh,Hany,Nader,Adel,Saeed,Faisal,Sultan,Fahd,Majed,Bandar,Rayan,Talal,Nawaf,Salman,Rashed,Hamad,Abdullah,Abdulrahman,Abdulaziz,Mohammed,Yousef,Faisal,Meshal",
        'first_female': "Fatima,Aisha,Mariam,Zainab,Khadija,Yasmin,Nour,Lina,Sara,Amira,Mona,Dina,Rania,Salma,Farida,Hana,Malek,Jana,Habiba,Maya,Laila,Nadine,Farah,Jude,Retaj,Tala,Reem,Ghada,Maha,Abeer,Sahar,Amal,Iman,Huda,Asma,Noura,Sarah,Haya,Al-Anoud,Latifa,Shaikha,Maitha,Shamma,Salama,Mariam,Fatma,Alya,Aisha,Hessa,Mahra",
        'middle_male': "bin Muhammad,bin Ahmed,bin Ali,bin Omar,bin Ibrahim,bin Mustafa,bin Hassan,bin Hussein,bin Abdullah,bin Abdulrahman,bin Abdulaziz,Muhammad,Ahmed,Mahmoud,Ali,Omar,Youssef,Ibrahim,Mustafa,Khaled,Tarek,Hassan,Hussein,Karim,Hamza,Anas,Amr,Osama,Waleed,Ayman,Rami,Saeed,Faisal,Sultan,Fahd,Majed,Bandar,Rayan,Talal,Nawaf,Salman,Rashed,Hamad,Abdullah,Abdulrahman,Abdulaziz,Yousef,Faisal,Meshal,Saad",
        'middle_female': "bint Muhammad,bint Ahmed,bint Ali,bint Omar,bint Ibrahim,bint Abdullah,bint Abdulrahman,bint Abdulaziz,Fatima,Aisha,Mariam,Zainab,Khadija,Yasmin,Nour,Lina,Sara,Amira,Mona,Dina,Rania,Salma,Farida,Hana,Jana,Habiba,Maya,Laila,Nadine,Farah,Jude,Reem,Ghada,Maha,Abeer,Sahar,Amal,Iman,Huda,Asma,Noura,Sarah,Haya,Latifa,Shaikha,Maitha,Shamma,Salama,Fatma,Alya",
        'last': "Al-Farsi,Al-Mansoori,Al-Otaibi,Al-Dosari,Al-Ghamdi,Al-Zahrani,Al-Harbi,Al-Mutairi,Al-Shammari,Al-Anazi,Al-Ruwaili,Al-Dossary,Al-Shehri,Al-Qahtani,Al-Yami,Al-Subaie,Al-Khaldi,Al-Harthi,Al-Thani,Al-Maktoum,Al-Nahyan,Al-Nuaimi,Al-Suwaidi,Al-Sayegh,Al-Ali,Al-Haddad,Al-Saleh,Al-Gamil,Al-Masri,Al-Naggar,El-Sayed,El-Din,El-Shamy,El-Ghandour,El-Haddad,El-Kady,El-Masry,Haddad,Khoury,Saab,Sarkis,Tahan,Najjar,Hariri,Ghanem,Awad,Mansour,Younes,Kanaan,Darwish,Habibi,Karam,Nader,Gaber,Khalil,Zaki,Fahmy,Rashed,Sultan,Mansour,Younis,Hariri,Ghanem,Awad,Darwish,Tahan,Najjar,Sarkis,Kanaan,Saab,Farhat,Jaber,Mourad,Khoury,Assaf,Saba,Shami,Bitar,Saliba,Atiyeh,Rahal,Daher,Tawil,Khail,Mattar,Moussa,Haddad,Suleiman,Essa,Ibrahim,Yousef,Kamal,Shakir,Qasim,Rami,Waleed,Ayman,Tarek,Faisal,Saeed"
    }

    # 9. SLAVIC (RU, UA, BY, PL, CZ, SK, BG, RS, HR, SI, etc.)
    data['slavic'] = {
        'first_male': "Alexander,Dmitry,Sergey,Andrey,Alexey,Maxim,Ivan,Artyom,Mikhail,Vladimir,Nikolay,Igor,Yury,Pavel,Anton,Denis,Roman,Oleg,Konstantin,Ilya,Vladislav,Vyacheslav,Stanislav,Jan,Piotr,Krzysztof,Andrzej,Tomasz,Grzegorz,Marcin,Michal,Pawel,Lukasz,Jakub,Mateusz,Wojciech,Jiri,Josef,Petr,Jaroslav,Martin,Tomas,Miroslav,Frantisek,Zdenek,Ivan,Dragan,Zoran,Milan,Goran",
        'first_female': "Anastasia,Maria,Sofia,Anna,Victoria,Daria,Elizaveta,Ekaterina,Ksenia,Alina,Polina,Julia,Olga,Tatiana,Elena,Natalia,Irina,Svetlana,Marina,Anna,Maria,Katarzyna,Malgorzata,Agnieszka,Barbara,Krystyna,Ewa,Elzbieta,Zofia,Janina,Krystyna,Jana,Marie,Eva,Hana,Anna,Lenka,Katerina,Lucie,Vera,Jaroslava,Petra,Milena,Jelena,Milica,Marija,Dragana,Ljiljana,Snezana,Ivana",
        'middle_male': "Alexandrovich,Dmitrievich,Sergeevich,Andreevich,Alexeevich,Maximovich,Ivanovich,Artyomovich,Mikhailovich,Vladimirovich,Nikolaevich,Igorovich,Yurievich,Pavlovich,Antonovich,Denisovich,Romanovich,Olegovich,Konstantinovich,Ilyich,Vladislavovich,Vyacheslavovich,Stanislavovich,Petrovich,Wojciechovich,Janovich,Tomaszovich,Marcinovich,Draganovich,Milanovich,Zoranovich,Goranovich,Miroslavovich,Jaroslavovich,Frantisekovich,Zdenekovich,Miloradovich,Dusanovich,Nikolovich,Bogdanovich,Brankovich,Slobodanovich,Jovanovich,Alexander,Petr,Jan,Pavel,Tomas,Jiri,Ivan",
        'middle_female': "Alexandrovna,Dmitrievna,Sergeevna,Andreevna,Alexeevna,Maximovna,Ivanovna,Artyomovna,Mikhailovna,Vladimirovna,Nikolaevna,Igorovna,Yurievna,Pavlovna,Antonovna,Denisovna,Romanovna,Olegovna,Konstantinovna,Ilyinichna,Vladislavovna,Vyacheslavovna,Stanislavovna,Petrovna,Janina,Maria,Anna,Katarzyna,Eva,Hana,Milena,Jelena,Milica,Marija,Dragana,Snezana,Ivana,Jana,Marie,Lenka,Katerina,Lucie,Vera,Jaroslava,Petra,Elena,Natalia,Irina,Svetlana,Marina",
        'last': "Ivanov,Smirnov,Kuznetsov,Popov,Vasiliev,Petrov,Sokolov,Mikhailov,Fedorov,Morozov,Novikov,Yakovlev,Nikitin,Vorobiev,Soloviev,Vasilkova,Kowalski,Nowak,Wiśniewski,Wójcik,Kowalczyk,Kamiński,Lewandowski,Zieliński,Szymański,Woźniak,Dvořák,Novák,Svoboda,Novotný,Dvořáková,Nováková,Svobodová,Novotná,Horák,Krava,Nenadovic,Jovanovic,Petrovic,Djordjevic,Nikolic,Milosevic,Stojanovic,Ilic,Pavlovic,Markovic,Popovic,Kovacevic,Vukovic,Hodzic,Kozlov,Morozov,Petrov,Volkov,Lebedev,Semenov,Egorov,Pavlov,Kozlova,Morozova,Petrova,Volkova,Lebedeva,Semenova,Egorova,Pavlova,Stepashin,Galkin,Turgenev,Dostoevsky,Tolstoy,Chekhov,Pushkin,Gogol,Bulgakov,Nabokov,Pasternak,Solzhenitsyn,Lermontov,Krylov,Nekrasov,Blok,Akhmatova,Tsvetaeva,Mandelshtam,Brodsky,Mayakovsky,Yesenin,Sholokhov,Bunin,Gorky,Kuprin,Andreyev,Sologub,Bely,Remizov,Shevchenko,Franko"
    }

    # 10. NORDIC (SE, NO, DK, IS, FI, etc.)
    data['nordic'] = {
        'first_male': "Lars,Anders,Erik,Mikael,Johan,Per,Karl,Peter,Jan,Thomas,Daniel,Fredrik,Andreas,Jonas,Magnus,Mattias,Emil,William,Lucas,Hugo,Oliver,Oscar,Liam,Elias,Alexander,Noah,Matti,Jukka,Timo,Mikko,Juha,Pekka,Hannu,Heikki,Seppo,Antti,Jari,Pentti,Eero,Jonas,Marius,Emil,Henrik,Kristian,Hakon,Sverre,Trygve,Finn,Sigurd,Ragnar",
        'first_female': "Maria,Elisabeth,Anna,Kristina,Margareta,Eva,Karin,Birgitta,Ingrid,Marie,Sofia,Emma,Alice,Maja,Elsa,Astrid,Alma,Wilma,Freja,Saga,Ebba,Olivia,Tuula,Pirjo,Sari,Anna,Minna,Marja,Leena,Riitta,Ulla,Eeva,Päivi,Helena,Tarja,Ingrid,Astrid,Solveig,Kari,Bjorg,Randi,Liv,Britt,Gerd,Wenche,Hilde,Heidi,Silje,Hanne,Marit",
        'middle_male': "Lars,Anders,Erik,Mikael,Johan,Per,Karl,Peter,Jan,Thomas,Daniel,Fredrik,Andreas,Jonas,Magnus,Mattias,Emil,William,Lucas,Hugo,Oliver,Oscar,Liam,Elias,Alexander,Noah,Matti,Jukka,Timo,Mikko,Juha,Pekka,Hannu,Heikki,Seppo,Antti,Jari,Pentti,Eero,Jonas,Marius,Henrik,Kristian,Hakon,Trygve,Finn,Sigurd,Ragnar,Bjorn,Sven",
        'middle_female': "Maria,Elisabeth,Anna,Kristina,Margareta,Eva,Karin,Birgitta,Ingrid,Marie,Sofia,Emma,Alice,Maja,Elsa,Astrid,Alma,Wilma,Freja,Saga,Ebba,Olivia,Tuula,Pirjo,Sari,Minna,Marja,Leena,Riitta,Ulla,Eeva,Päivi,Helena,Tarja,Solveig,Kari,Bjorg,Randi,Liv,Britt,Gerd,Wenche,Hilde,Heidi,Silje,Hanne,Marit,Kaisa,Aino,Liisa",
        'last': "Andersson,Johansson,Karlsson,Nilsson,Eriksson,Larsson,Olsson,Persson,Svensson,Gustafsson,Pettersson,Jonsson,Jansson,Hansson,Bengtsson,Jönsson,Lindberg,Jakobsson,Magnusson,Olofsson,Lindström,Lindqvist,Sandberg,Gustavsson,Finn,Virtanen,Korhonen,Nieminen,Mäkinen,Mäkelä,Hämäläinen,Laine,Heikkinen,Koskinen,Järvinen,Hansen,Johansen,Olsen,Larsen,Andersen,Pedersen,Nilsen,Kristiansen,Jensen,Karlsen,Johnsen,Pettersen,Eriksen,Berg,Haugen,Nielsen,Jensen,Hansen,Pedersen,Andersen,Larsen,Nielsen,Rasmussen,Olsen,Petersen,Madsen,Kristensen,Olsen,Bakke,Solberg,Sorensen,Lund,Haugen,Sandvik,Moen,Nygard,Ruud,Ostby,Fossum,Jacobsen,Mikkelsen,Knutsen,Ronneberg,Lie,Aas,Myhre,Wangen,Tangen,Krogh,Dahl,Halvorsen,Amundsen,Grieg,Ibsen,Munch,Hamsun,Undset,Bjornson,Lie,Kielland,Elster,Nansen,Sverdrup,Wergeland"
    }

    # 11. CHINESE (CN, TW, HK, SG)
    data['chinese'] = {
        'first_male': "Wei,Yi,Hao,Xin,Yu,Jian,Jun,Bo,Tao,Feng,Qiang,Lei,Ming,Gang,Yong,Guang,Guo,Hui,Dong,Zhi,Yuan,Heng,Long,Fei,Xiang,Peng,Kai,Sheng,Ping,Li,Wen,An,Hong,Bin,Ran,Chen,Rui,Xi,Zhen,Shuai,Ning,Zhe,Han,Yue,Cheng,Teng,Kun,Feng,Zhuo,Biao",
        'first_female': "Fang,Xiuying,Li,Min,Jing,Yan,Li,Juan,Lan,Ling,Ting,Na,Ying,Hong,Mei,Jie,Wen,Qian,Yue,Ting,Dan,Lu,Ping,Hui,Jia,Xia,Yun,Rong,Hua,Zhen,Shu,Qing,Chun,Feng,Jing,Lin,Na,Ying,Rui,Ning,Zhi,Xuan,Meng,Ting,Xin,Wei,Fei,Zhu,Heng,He",
        'middle_male': "Zi,Xiao,Wen,Jia,Yi,Ze,Yu,Guo,Hong,Jian,Zhi,De,Da,Xing,Hai,Tian,Shi,Sheng,Shu,En,Zhen,Chao,Cheng,Jun,Hao,Xuan,Kai,Peng,Bo,Hui,Yong,Xin,Ming,Zhe,Han,Yu,Chen,Rui,Xi,Ning,Zhe,Han,Yue,Cheng,Teng,Kun,Feng,Zhuo,Biao,Zhi",
        'middle_female': "Zi,Xiao,Jia,Yi,Ze,Yu,Mei,Li,Ying,Hu,Shu,Qing,Chun,Feng,Jing,Lin,Na,Ying,Rui,Ning,Zhi,Xuan,Meng,Ting,Xin,Wei,Fei,Zhu,Heng,He,Fang,Xiuying,Li,Min,Jing,Yan,Li,Juan,Lan,Ling,Ting,Na,Ying,Hong,Mei,Jie,Wen,Qian,Yue,Ting",
        'last': "Wang,Li,Zhang,Liu,Chen,Yang,Huang,Zhao,Wu,Zhou,Xu,Sun,Ma,Zhu,Hu,Guo,He,Lin,Gao,Luo,Zheng,Liang,Xie,Song,Tang,Xu,Han,Cao,Feng,Deng,Cao,Zeng,Peng,Xiao,Tian,Dong,Yuan,Pan,Tian,Du,Ye,Cheng,Mao,Jin,Hou,Duan,Lu,Wei,Shao,Qian,Jiang,Shen,Guan,Yao,Tan,Luo,Lai,Jin,Bai,Qiao,Shao,Lu,Wan,Long,Mao,Duan,Bei,Xie,Qian,Pan,Du,Ye,Cheng,Hou,Jin,Wei,Lu,Yu,Su,Pan,Kong,Cui,Kang,Qiu,Qin,Jiang,Duan,Lei,Meng,Gu,Yin,Zhuo,Ji,Sima,Ouyang,Zhuge,Murong,Shangguan,Gongsun"
    }

    # 12. JAPANESE (JP)
    data['japanese'] = {
        'first_male': "Hiroshi,Kenji,Takashi,Akira,Satoshi,Makoto,Osamu,Koji,Shigeru,Toru,Yoshio,Kiyoshi,Kazuo,Masao,Takahiro,Daisuke,Naoki,Ryota,Shota,Kenta,Yuto,Ren,Hiroto,Yuma,Haruto,Sota,Riku,Minato,Yusei,Hinata,Kazuki,Shinji,Takuya,Daiki,Kohei,Shunsuke,Yuki,Kazuma,Taiga,Kaito,Ryo,Ken,Jiro,Taro,Saburo,Goro,Ichiro,Kei,Jun,Sho",
        'first_female': "Yoko,Keiko,Kazuko,Sachiko,Mayumi,Chiyo,Yoshiko,Kiyoko,Masako,Aiko,Kaori,Yuki,Miho,Emi,Mai,Rin,Himari,Hina,Yua,Sakura,Ichika,Akari,Sara,Aoi,Mio,Niko,Haruka,Nanami,Misaki,Ai,Yui,Rio,Natsuki,Manami,Ayaka,Yuka,Maki,Natsumi,Kana,Asuka,Shiori,Riko,Miyu,Yuriko,Chinatsu,Emiko,Noriko,Tomoko,Kumiko,Naomi",
        'middle_male': "Hiro,Ken,Taka,Aki,Sato,Mako,Osa,Koji,Shig,Toru,Yoshi,Kiyo,Kazu,Masa,Takahiro,Daisuke,Naoki,Ryota,Shota,Kenta,Yuto,Ren,Hiroto,Yuma,Haruto,Sota,Riku,Minato,Yusei,Hinata,Kazuki,Shinji,Takuya,Daiki,Kohei,Shunsuke,Yuki,Kazuma,Taiga,Kaito,Ryo,Ken,Jiro,Taro,Saburo,Goro,Ichiro,Kei,Jun,Sho",
        'middle_female': "Yo,Kei,Kazu,Sachi,Mayu,Chiyo,Yoshi,Kiyo,Masa,Ai,Kao,Yuki,Miho,Emi,Mai,Rin,Himari,Hina,Yua,Sakura,Ichi,Aka,Sara,Aoi,Mio,Niko,Haru,Nana,Misa,Ai,Yui,Rio,Natsu,Mana,Aya,Yu,Maki,Natsu,Kana,Asu,Shio,Ri,Miyu,Yuri,Chi,Emi,Nori,Tomo,Kumi,Nao",
        'last': "Sato,Suzuki,Takahashi,Tanaka,Watanabe,Ito,Yamamoto,Nakamura,Kobayashi,Kato,Yoshida,Yamada,Sasaki,Yamaguchi,Matsumoto,Inoue,Kimura,Hayashi,Shimizu,Yamazaki,Mori,Abe,Ikeda,Hashimoto,Yamashita,Ishikawa,Nakajima,Maeda,Fujita,Ogawa,Goto,Hasegawa,Ishii,Kondo,Saito,Sakamoto,Endo,Aoki,Fujii,Nishimura,Fujiwara,Okamoto,Matsui,Nakagawa,Nakano,Harada,Ono,Tamura,Takeuchi,Kaneko,Nishida,Arai,Kojima,Wada,Ueda,Morimoto,Hana,Kuroda,Sano,Shiraishi,Fujimoto,Ueno,Ono,Saito,Kondo,Chiba,Hasegawa,Goto,Ishii,Aoki,Sakamoto,Ichikawa,Fujii,Kubo,Koizumi,Shibata,Suga,Ishihara,Kuroda,Fukuda,Hashimoto,Mori,Abe,Ikeda,Inoue,Kimura,Hayashi,Shimizu,Yamazaki,Nakajima,Maeda,Fujita,Ogawa,Endo,Nishimura,Okamoto,Matsui,Nakagawa,Nakano"
    }

    # 13. KOREAN (KR, KP)
    data['korean'] = {
        'first_male': "Min-jun,Seo-jun,Ye-jun,Ju-won,Do-yun,Joon-woo,Geon-woo,Ji-hun,Hyun-woo,Woo-jin,Ji-hu,Seo-jin,Min-jae,Ha-jun,Do-hyun,Sung-min,Jae-hyun,Tae-hyun,Young-soo,Dong-hyun,Sang-hun,Min-seok,Jin-woo,Jun-seok,Chul-soo,Young-chul,Man-soo,Sung-woo,Kwang-su,Byung-chul,Jung-ho,Ki-tae,Dae-hyun,Jae-hyuk,Tae-young,Dong-jun,Kwang-min,Seong-hun,Woo-ram,Jin-ho,Seung-woo,Ji-sung,Young-ho,Dong-wook,Tae-wook,Seung-jin,Jae-min,Jun-young,Hyun-jun,Dong-geun",
        'first_female': "Seo-yeon,Min-seo,Ji-woo,Seo-hyeon,Ji-min,Ha-eun,Seo-a,Ji-a,Chae-won,Ji-yoo,Eun-ji,Hye-jin,Ji-young,Mi-kyung,Young-sook,Jung-sook,Eun-sook,Hyun-sook,Sun-hee,Young-hee,Kyung-hee,Mi-ran,Sun-young,Hye-young,Eun-young,Mi-jung,Ji-hye,So-young,Min-ji,Hye-min,Chae-eun,Da-eun,Ye-eun,Yoon-ah,Ji-won,Hana,Eun-bi,Yoo-jin,Min-a,So-hee,Su-bin,Hye-won,Ji-hyun,Ji-eun,Hyo-jin,So-yeon,Ye-won,Hee-jin,Kyung-ah,Seul-gi",
        'middle_male': "Min,Seo,Ye,Ju,Do,Joon,Geon,Ji,Hyun,Woo,Sang,Jin,Jun,Chul,Young,Man,Sung,Kwang,Byung,Jung,Ki,Dae,Jae,Tae,Dong,Kwang,Seong,Woo,Jin,Seung,Ji,Young,Dong,Tae,Seung,Jae,Jun,Hyun,Dong,Hyuk,Yong,Pil,Seok,Beom,Ho,Hun,Bin,Wook,Sub,Jae",
        'middle_female': "Seo,Min,Ji,Ha,Chae,Eun,Hye,Mi,Young,Jung,Sun,Kyung,So,Ye,Yoon,Hana,Yoo,Su,Hyo,Kyung,Seul,Ae,Hee,Sook,Hui,Kyung,Ran,Won,Na,Ri,Da,Yeon,Ah,Bi,Won,Hyun,Eun,Jin,Young,Hye,Jung,Sun,Mi,So,Min,Ji,Hye,So,Min,Ji",
        'last': "Kim,Lee,Park,Choi,Jung,Kang,Cho,Yoon,Jang,Lim,Han,Oh,Seo,Shin,Kwon,Hwang,Ahn,Song,Jeon,Hong,Yoo,Sun,Suh,Im,Cha,Ko,Nam,Sim,Ryu,Noo,Chun,Ha,Moon,Kook,Ryu,Min,Kwang,Jin,Byung,Chul,Dae,Man,Pil,Suk,Woo,Bin,Yeon,Seok,Hyuk,Beom,Kim,Lee,Park,Choi,Jung,Kang,Cho,Yoon,Jang,Lim,Han,Oh,Seo,Shin,Kwon,Hwang,Ahn,Song,Jeon,Hong,Yoo,Sun,Suh,Im,Cha,Ko,Nam,Sim,Ryu,Noo,Chun,Ha,Moon,Kook,Ryu,Min,Kwang,Jin,Byung,Chul,Dae,Man,Pil,Suk,Woo,Bin,Yeon,Seok,Hyuk,Beom"
    }

    # 14. INDIAN / SOUTH ASIAN (IN, PK, BD, LK, NP)
    data['indian'] = {
        'first_male': "Aarav,Vihaan,Vivaan,Ananya,Kabir,Ishaan,Arjun,Aditya,Krishna,Sai,Rahul,Amit,Sanjay,Vijay,Rajesh,Anil,Sunil,Ramesh,Suresh,Dinesh,Mahesh,Harish,Ravi,Raj,Alok,Deepak,Sandeep,Vikram,Manoj,Pankaj,Ashok,Arvind,Sanjay,Karan,Rohan,Dev,Samar,Ranveer,Ranbir,Varun,Sidharth,Ayush,Dhruv,Shreyas,Pranav,Adithya,Nikhil,Abhishek,Ganesh,Karthik",
        'first_female': "Aadhya,Diya,Ananya,Ira,Saanvi,Aanya,Aaradhya,Prisha,Riya,Anika,Pooja,Priya,Neha,Anjali,Kiran,Jyoti,Sunita,Anita,Geeta,Kavita,Meena,Seema,Rekha,Asha,Lata,Sushma,Sharda,Suman,Pinky,Ritu,Sapna,Shweta,Divya,Nisha,Swati,Preeti,Aishwarya,Deepika,Priyanka,Katrina,Kareena,Anushka,Sonam,Alia,Shraddha,Kiara,Janhvi,Sara,Kriti,Disha",
        'middle_male': "Kumar,Prasad,Singh,Lal,Chandra,Deo,Nath,Ram,Dutt,Charan,Karan,Sen,Rao,Mohan,Gopal,Shekhar,Kishore,Babu,Bhushan,Murthy,Reddy,Naidu,Iyer,Iyengar,Pillai,Nair,Sharma,Gupta,Patel,Shah,Mehta,Joshi,Trivedi,Pathak,Dubey,Pandey,Mishra,Tiwari,Tripathi,Chaturvedi,Abhishek,Ganesh,Karthik,Aarav,Vihaan,Vivaan,Kabir,Ishaan,Arjun,Aditya",
        'middle_female': "Kumari,Devi,Bai,Lata,Kiran,Jyoti,Sunita,Anita,Geeta,Kavita,Meena,Seema,Rekha,Asha,Sushma,Sharda,Suman,Ritu,Sapna,Shweta,Divya,Nisha,Swati,Preeti,Pooja,Priya,Neha,Anjali,Aadhya,Diya,Ananya,Ira,Saanvi,Aanya,Aaradhya,Prisha,Riya,Anika,Aishwarya,Deepika,Priyanka,Katrina,Kareena,Anushka,Sonam,Alia,Shraddha,Kiara,Janhvi,Sara",
        'last': "Sharma,Gupta,Patel,Singh,Kumar,Sen,Das,Banerjee,Chatterjee,Mukherjee,Bose,Ghosh,Roy,Dutta,Choudhury,Nair,Pillai,Menon,Iyer,Iyengar,Reddy,Naidu,Rao,Murthy,Joshi,Mehta,Shah,Trivedi,Vyas,Pandya,Dubey,Pandey,Mishra,Tiwari,Tripathi,Chaturvedi,Yadav,Prasad,Lal,Bose,Jha,Choudhary,Raza,Khan,Ahmed,Ali,Malik,Butt,Dar,Bhat,Aiyar,Kulkarni,Deshpande,Bhat,Kaur,Grewal,Dhillon,Sidhu,Gill,Sandhu,Mann,Cheema,Bajwa,Randhawa,Chahal,Johal,Sidhu,Puri,Malhotra,Kapur,Khanna,Mehra,Sethi,Anand,Sawhney,Sodhi,Talwar,Chopra,Kapoor,Nanda,Oberoi,Bhasin,Bakshi,Sahni,Gujral,Kohli,Bahl,Madan,Suri,Ohri,Trehan,Sarin,Wadhwa,Kakar,Juneja,Arora,Batra,Grover,Chawla"
    }

    # 15. AFRICAN (NG, GH, KE, TZ, ZA, etc.)
    data['african'] = {
        'first_male': "Chidi,Olumide,Babajide,Kofi,Kwame,Yaw,Mensah,Moussa,Abdoulaye,Ousmane,Lamine,Mamadou,Sekou,Bakary,Boubacar,Modibo,Amadou,Ibrahim,Oumar,Youssouf,Kamau,Njoroge,Mwangi,Maina,Karanja,Kimani,Otieno,Ochieng,Onyango,Okeyo,Odhiambo,Okoth,Juma,Ali,Said,Khamis,Bakari,Salim,Omar,Hamisi,Musa,Yusuf,Sipho,Thabo,Bongani,Sibusiso,Lwazi,Muzi,Mandla,Themba",
        'first_female': "Chioma,Oluchi,Chinyere,Ama,Akosua,Abena,Esi,Yaa,Adjoa,Afua,Fatoumata,Mariam,Awa,Aminata,Oumou,Kadidia,Fanta,Salamatou,Hawa,Kadiatou,Wanjiku,Wambui,Wangari,Njeri,Wanjiru,Mumbi,Akinyi,Atieno,Adhiambo,Awour,Onyango,Achieng,Fatuma,Asha,Zainabu,Rehema,Halima,Mwanahamis,Hadija,Chiku,Lindiwe,Thandiwe,Nomvula,Zanele,Naledi,Lerato,Sibongile,Busisiwe,Puleng,Mpho",
        'middle_male': "Tunde,Segun,Femi,Kofi,Kwame,Yaw,Moussa,Abdoulaye,Ousmane,Lamine,Mamadou,Sekou,Bakary,Boubacar,Modibo,Amadou,Ibrahim,Oumar,Youssouf,Kamau,Njoroge,Mwangi,Maina,Karanja,Kimani,Otieno,Ochieng,Onyango,Okeyo,Odhiambo,Okoth,Juma,Ali,Said,Khamis,Bakari,Salim,Omar,Hamisi,Musa,Yusuf,Sipho,Thabo,Bongani,Sibusiso,Lwazi,Muzi,Mandla,Themba,Chidi",
        'middle_female': "Chioma,Oluchi,Chinyere,Ama,Akosua,Abena,Esi,Yaa,Adjoa,Afua,Fatoumata,Mariam,Awa,Aminata,Oumou,Kadidia,Fanta,Salamatou,Hawa,Kadiatou,Wanjiku,Wambui,Wangari,Njeri,Wanjiru,Mumbi,Akinyi,Atieno,Adhiambo,Awour,Onyango,Achieng,Fatuma,Asha,Zainabu,Rehema,Halima,Mwanahamis,Hadija,Chiku,Lindiwe,Thandiwe,Nomvula,Zanele,Naledi,Lerato,Sibongile,Busisiwe,Puleng,Mpho,Nneka",
        'last': "Okonkwo,Adebayo,Onyema,Mensah,Osei,Appiah,Keita,Diallo,Traore,Sow,Coulibaly,Diara,Kone,Dembele,Mwangi,Maina,Njoroge,Karanja,Otieno,Ochieng,Onyango,Ondieki,Said,Khamis,Bakari,Juma,Mthembu,Khumalo,Dlamini,Ndlovu,Zulu,Buthelezi,Sithole,Nene,Mokoena,Lefebvre,Nkosi,Phiri,Banda,Tembo,Moyo,Sibanda,Ndlovu,Nkomo,Chirwa,Gondwe,Hara,Mhango,Kaira,Mulenga,Baloyi,Tshabalala,Molefe,Mthembu,Zuma,Phiri,Banda,Tembo,Moyo,Sibanda,Ndlovu,Nkomo,Chirwa,Gondwe,Hara,Mhango,Kaira,Mulenga,Mwamba,Chansa,Kunda,Musonda,Phiri,Banda,Tembo,Moyo,Sibanda,Ndlovu,Nkomo,Chirwa,Gondwe,Hara,Mhango,Kaira,Mulenga,Mwamba,Chansa,Kunda,Musonda,Kapwepwe,Kaunda,Nkumbula,Mwanawasa,Banda,Lungu,Hichilema,Mutati,Nalumango"
    }

    # 16. GREEK (GR, CY)
    data['greek'] = {
        'first_male': "Giorgos,Giannis,Kostas,Dimitris,Nikos,Panagiotis,Vasilis,Christos,Michalis,Andreas,Spyros,Alexandros,Ioannis,Konstantinos,Georgios,Nikolaos,Dimitrios,Vasileios,Athanasios,Evangelos,Stavros,Charalambos,Marios,Kyriakos,Fotis,Petros,Pavlos,Stefanos,Theodoros,Antonios,Grigoris,Manolis,Stelios,Michail,Angelos,Stratos,Thanasis,Aris,Leonidas,Sokratis,Periklis,Achilleas,Odysseas,Orestis,Hector,Jason,Paris,Onyx,Adonis,Apollo",
        'first_female': "Maria,Eleni,Katerina,Georgia,Sofia,Vasiliki,Angeliki,Dimitra,Ioanna,Konstantina,Anastasia,Irini,Chrysoula,Evangelia,Eirini,Christina,Despoina,Anna,Marina,Athina,Niki,Stavroula,Stella,Antonia,Alexandra,Olga,Zoi,Eleni,Panagiota,Vassiliki,Katarina,Georgia,Sophia,Angelica,Demetra,Johanna,Constantina,Anastasia,Irene,Chrisa,Eva,Tina,Penny,Fofi,Litsa,Roula,Gogo,Voula,Tonia,Katy",
        'middle_male': "Giorgos,Giannis,Kostas,Dimitris,Nikos,Panagiotis,Vasilis,Christos,Michalis,Andreas,Spyros,Alexandros,Ioannis,Konstantinos,Georgios,Nikolaos,Dimitrios,Vasileios,Athanasios,Evangelos,Stavros,Charalambos,Marios,Kyriakos,Fotis,Petros,Pavlos,Stefanos,Theodoros,Antonios,Grigoris,Manolis,Stelios,Michail,Angelos,Stratos,Thanasis,Aris,Leonidas,Sokratis,Periklis,Achilleas,Odysseas,Orestis,Hector,Jason,Paris,Onyx,Adonis,Apollo",
        'middle_female': "Maria,Eleni,Katerina,Georgia,Sofia,Vasiliki,Angeliki,Dimitra,Ioanna,Konstantina,Anastasia,Irini,Chrysoula,Evangelia,Eirini,Christina,Despoina,Anna,Marina,Athina,Niki,Stavroula,Stella,Antonia,Alexandra,Olga,Zoi,Eleni,Panagiota,Vassiliki,Katarina,Georgia,Sophia,Angelica,Demetra,Johanna,Constantina,Anastasia,Irene,Chrisa,Eva,Tina,Penny,Fofi,Litsa,Roula,Gogo,Voula,Tonia,Katy",
        'last': "Papadopoulos,Papageorgiou,Papaioannou,Papanikolaou,Papandreou,Papavasiliou,Papastavrou,Papadimitriou,Papakostas,Papavasiliou,Georgiou,Dimitriou,Nikolaou,Vasileiou,Konstantinou,Ioannou,Michail,Andreas,Spyrou,Alexandrou,Athanasiou,Evangelou,Stavrou,Charalambous,Mariou,Kyriakou,Fotiou,Petrou,Pavlou,Stefanou,Theodorou,Antoniou,Grigoriou,Manoli,Steliou,Michailidou,Angelou,Stratou,Thanasi,Aris,Giannopoulos,Vasiliou,Georgiou,Dimitriou,Nikolaou,Vasileiou,Konstantinou,Ioannou,Michail,Andreas,Spyrou,Alexandrou,Athanasiou,Evangelou,Stavrou,Charalambous,Mariou,Kyriakou,Fotiou,Petrou,Pavlou,Stefanou,Theodorou,Antoniou,Grigoriou,Manoli,Steliou,Michailidou,Angelou,Stratou,Thanasi,Aris,Stefanopoulos,Giannitsis,Christodoulou,Panagiotou,Papachristou,Karakostas,Margaritis,Galanis,Sideris,Raptis,Papas,Lekkas,Karras,Drakos,Tsakiridis,Vlachos,Psarras,Diamantis"
    }

    # 17. TURKISH (TR)
    data['turkish'] = {
        'first_male': "Yusuf,Mustafa,Ahmet,Mehmet,Ali,Huseyin,Hasan,Ibrahim,Halil,Ismail,Osman,Ramazan,Omer,Murat,Suleyman,Salih,Fatih,Sinan,Selim,Yavuz,Kaan,Kerem,Burak,Emre,Onur,Can,Arda,Mert,Ege,Baris,Deniz,Volkan,Serkan,Gokhan,Hakan,Alper,Tolga,Orhan,Kemal,Cem,Bulent,Erkan,Turgut,Yasin,Umut,Ozgur,Bora,Cenk,Tarik,Levent",
        'first_female': "Fatma,Ayse,Emine,Hatice,Zeynep,Elif,Merve,Gamze,Busra,Kubra,Betul,Seda,Yasemin,Dilek,Filiz,Hulya,Songul,Arzu,Leyla,Sibel,Deniz,Derya,Duygu,Pinar,Bahar,Melis,Ceren,Irem,Ebru,Asli,Selin,Gizem,Buse,Ozge,Tugba,Hande,Berna,Didem,Demet,Nilgun,Sevgi,Nur,Hilal,Sena,Esra,Rabia,Sumeyye,Zelal,Berfin,Rozerin",
        'middle_male': "Can,Efe,Mert,Yusuf,Mustafa,Ahmet,Mehmet,Ali,Huseyin,Hasan,Ibrahim,Halil,Ismail,Osman,Ramazan,Omer,Murat,Suleyman,Salih,Fatih,Sinan,Selim,Yavuz,Kaan,Kerem,Burak,Emre,Onur,Arda,Ege,Baris,Deniz,Volkan,Serkan,Gokhan,Hakan,Alper,Tolga,Orhan,Kemal,Cem,Bulent,Erkan,Turgut,Yasin,Umut,Ozgur,Bora,Cenk,Tarik",
        'middle_female': "Nur,Gül,Su,Fatma,Ayse,Emine,Hatice,Zeynep,Elif,Merve,Gamze,Busra,Kubra,Betul,Seda,Yasemin,Dilek,Filiz,Hulya,Songul,Arzu,Leyla,Sibel,Deniz,Derya,Duygu,Pinar,Bahar,Melis,Ceren,Irem,Ebru,Asli,Selin,Gizem,Buse,Ozge,Tugba,Hande,Berna,Didem,Demet,Nilgun,Sevgi,Hilal,Sena,Esra,Rabia,Sumeyye,Zelal",
        'last': "Yilmaz,Kaya,Demir,Sahin,Celik,Yildiz,Yildirim,Ozturk,Aydin,Ozdemir,Arslan,Dogan,Kilic,Aslan,Cetin,Kara,Koc,Kurt,Ozkan,Ozer,Polat,Sari,Sen,Bulut,Erdoğan,Yavuz,Unal,Guler,Aksoy,Kose,Tas,Avci,Karakus,Gunes,Yalcin,Ay,Tekin,Kose,Kaptan,Peker,Ozcelik,Yigit,Yurt,Sert,Bas,Erdem,Gok,Can,Duman,Kose,Ozturk,Aydin,Ozdemir,Arslan,Dogan,Kilic,Aslan,Cetin,Kara,Koc,Kurt,Ozkan,Ozer,Polat,Sari,Sen,Bulut,Erdoğan,Yavuz,Unal,Guler,Aksoy,Kose,Tas,Avci,Karakus,Gunes,Yalcin,Ay,Tekin,Kose,Kaptan,Peker,Ozcelik,Yigit,Yurt,Sert,Bas,Erdem,Gok,Can,Duman,Kose,Kocak,Turan,Yildirim,Simsek,Polat,Coskun"
    }

    # 18. GLOBAL DEFAULT
    data['global_default'] = data['anglosphere']

    return data

def get_clean_list(name_string):
    # Split, strip, and filter empty
    names = [n.strip() for n in name_string.split(",") if n.strip()]
    # Deduplicate keeping order
    seen = set()
    clean_names = []
    for n in names:
        if n not in seen:
            seen.add(n)
            clean_names.append(n)
    return clean_names

def main():
    db_path = "data/names.sqlite"
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    
    # Connect and create tables
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    print("Dropping existing tables to clean database...")
    cursor.execute("DROP TABLE IF EXISTS first_names")
    cursor.execute("DROP TABLE IF EXISTS middle_names")
    cursor.execute("DROP TABLE IF EXISTS last_names")
    
    print("Creating tables and indexes...")
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS first_names (
        country_code VARCHAR(2) NOT NULL,
        gender CHAR(1) NOT NULL,
        name VARCHAR(100) NOT NULL
    )""")
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS middle_names (
        country_code VARCHAR(2) NOT NULL,
        gender CHAR(1) NOT NULL,
        name VARCHAR(100) NOT NULL
    )""")
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS last_names (
        country_code VARCHAR(2) NOT NULL,
        name VARCHAR(100) NOT NULL
    )""")
    
    # Create indexes for performance
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_first_names_cc_gen ON first_names(country_code, gender)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_middle_names_cc_gen ON middle_names(country_code, gender)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_last_names_cc ON last_names(country_code)")
    
    # 250 countries mapping to linguistic/cultural regions
    country_to_region = {
        # Dutch
        'NL': 'dutch', 'AW': 'dutch', 'CW': 'dutch', 'SX': 'dutch', 'BQ': 'dutch',
        # Germanic
        'DE': 'germanic', 'AT': 'germanic', 'CH': 'germanic', 'LI': 'germanic',
        # Anglosphere
        'US': 'anglosphere', 'GB': 'anglosphere', 'CA': 'anglosphere', 'AU': 'anglosphere',
        'NZ': 'anglosphere', 'IE': 'anglosphere', 'IM': 'anglosphere', 'JE': 'anglosphere',
        'GG': 'anglosphere', 'GI': 'anglosphere', 'BM': 'anglosphere', 'KY': 'anglosphere',
        'VG': 'anglosphere', 'VI': 'anglosphere', 'PR': 'anglosphere', 'UM': 'anglosphere',
        'AS': 'anglosphere', 'GU': 'anglosphere', 'MP': 'anglosphere', 'IO': 'anglosphere',
        'FK': 'anglosphere', 'SH': 'anglosphere', 'MS': 'anglosphere', 'TC': 'anglosphere',
        'AG': 'anglosphere', 'BS': 'anglosphere', 'BB': 'anglosphere', 'BZ': 'anglosphere',
        'DM': 'anglosphere', 'GD': 'anglosphere', 'GY': 'anglosphere', 'JM': 'anglosphere',
        'KN': 'anglosphere', 'LC': 'anglosphere', 'VC': 'anglosphere', 'TT': 'anglosphere',
        'FJ': 'anglosphere', 'PG': 'anglosphere', 'SB': 'anglosphere', 'VU': 'anglosphere',
        'WS': 'anglosphere', 'TO': 'anglosphere', 'TV': 'anglosphere', 'KI': 'anglosphere',
        'FM': 'anglosphere', 'MH': 'anglosphere', 'PW': 'anglosphere', 'CK': 'anglosphere',
        'NU': 'anglosphere', 'TK': 'anglosphere', 'AQ': 'anglosphere', 'BV': 'anglosphere',
        'CX': 'anglosphere', 'CC': 'anglosphere', 'HM': 'anglosphere', 'NF': 'anglosphere',
        'PN': 'anglosphere', 'GS': 'anglosphere',
        # French
        'FR': 'french', 'BE': 'french', 'LU': 'french', 'MC': 'french', 'GP': 'french',
        'MQ': 'french', 'GF': 'french', 'RE': 'french', 'YT': 'french', 'PF': 'french',
        'NC': 'french', 'WF': 'french', 'PM': 'french', 'BL': 'french', 'MF': 'french',
        'TF': 'french', 'HT': 'french',
        # Spanish
        'ES': 'spanish', 'MX': 'spanish', 'AR': 'spanish', 'CO': 'spanish', 'CL': 'spanish',
        'PE': 'spanish', 'VE': 'spanish', 'EC': 'spanish', 'GT': 'spanish', 'CU': 'spanish',
        'BO': 'spanish', 'DO': 'spanish', 'HN': 'spanish', 'PY': 'spanish', 'SV': 'spanish',
        'NI': 'spanish', 'CR': 'spanish', 'UY': 'spanish', 'PA': 'spanish', 'GQ': 'spanish',
        # Portuguese
        'PT': 'portuguese', 'BR': 'portuguese', 'AO': 'portuguese', 'MZ': 'portuguese',
        'CV': 'portuguese', 'GW': 'portuguese', 'TL': 'portuguese', 'ST': 'portuguese',
        # Italian
        'IT': 'italian', 'SM': 'italian', 'VA': 'italian',
        # Arabic / Islamic
        'SA': 'arabic', 'EG': 'arabic', 'DZ': 'arabic', 'MA': 'arabic', 'AE': 'arabic',
        'IQ': 'arabic', 'JO': 'arabic', 'LB': 'arabic', 'SY': 'arabic', 'YE': 'arabic',
        'OM': 'arabic', 'QA': 'arabic', 'KW': 'arabic', 'BH': 'arabic', 'LY': 'arabic',
        'SD': 'arabic', 'TN': 'arabic', 'MR': 'arabic', 'DJ': 'arabic', 'SO': 'arabic',
        'KM': 'arabic', 'PS': 'arabic', 'EH': 'arabic',
        # Slavic
        'RU': 'slavic', 'UA': 'slavic', 'BY': 'slavic', 'PL': 'slavic', 'CZ': 'slavic',
        'SK': 'slavic', 'BG': 'slavic', 'RS': 'slavic', 'HR': 'slavic', 'SI': 'slavic',
        'BA': 'slavic', 'MK': 'slavic', 'ME': 'slavic', 'MD': 'slavic', 'KZ': 'slavic',
        'KG': 'slavic', 'TJ': 'slavic', 'TM': 'slavic', 'UZ': 'slavic', 'GE': 'slavic',
        'AM': 'slavic', 'AZ': 'slavic',
        # Nordic
        'SE': 'nordic', 'NO': 'nordic', 'DK': 'nordic', 'FI': 'nordic', 'IS': 'nordic',
        'FO': 'nordic', 'SJ': 'nordic', 'AX': 'nordic',
        # Chinese
        'CN': 'chinese', 'TW': 'chinese', 'HK': 'chinese', 'MO': 'chinese', 'SG': 'chinese',
        # Japanese
        'JP': 'japanese',
        # Korean
        'KR': 'korean', 'KP': 'korean',
        # Indian / South Asian
        'IN': 'indian', 'PK': 'indian', 'BD': 'indian', 'LK': 'indian', 'NP': 'indian',
        'BT': 'indian', 'MV': 'indian',
        # Turkish
        'TR': 'turkish',
        # Greek
        'GR': 'greek', 'CY': 'greek',
        # African
        'NG': 'african', 'GH': 'african', 'KE': 'african', 'TZ': 'african', 'ZA': 'african',
        'UG': 'african', 'ZM': 'african', 'ZW': 'african', 'MW': 'african', 'RW': 'african',
        'BI': 'african', 'ET': 'african', 'ER': 'african', 'SL': 'african',
        'LR': 'african', 'GM': 'african', 'SN': 'african', 'ML': 'african', 'GN': 'african',
        'CI': 'african', 'BF': 'african', 'TG': 'african', 'BJ': 'african', 'NE': 'african',
        'TD': 'african', 'CF': 'african', 'CM': 'african', 'GA': 'african', 'CG': 'african',
        'CD': 'african', 'AO': 'african', 'LS': 'african', 'SZ': 'african', 'BW': 'african',
        'NA': 'african', 'MG': 'african', 'MU': 'african', 'SC': 'african', 'YT': 'african',
        'SR': 'dutch',
    }
    
    all_countries = ['AW', 'AF', 'AO', 'AI', 'AX', 'AL', 'AD', 'AE', 'AR', 'AM', 'AS', 'AQ', 'TF', 'AG', 'AU', 'AT', 'AZ', 'BI', 'BE', 'BJ', 'BF', 'BD', 'BG', 'BH', 'BS', 'BA', 'BL', 'SH', 'BY', 'BZ', 'BM', 'BO', 'BQ', 'BR', 'BB', 'BN', 'BT', 'BV', 'BW', 'CF', 'CA', 'CC', 'CH', 'CL', 'CN', 'CI', 'CM', 'CD', 'CG', 'CK', 'CO', 'KM', 'CV', 'CR', 'CU', 'CW', 'CX', 'KY', 'CY', 'CZ', 'DE', 'DJ', 'DM', 'DK', 'DO', 'DZ', 'EC', 'EG', 'ER', 'EH', 'ES', 'EE', 'ET', 'FI', 'FJ', 'FK', 'FR', 'FO', 'FM', 'GA', 'GB', 'GE', 'GG', 'GH', 'GI', 'GN', 'GP', 'GM', 'GW', 'GQ', 'GR', 'GD', 'GL', 'GT', 'GF', 'GU', 'GY', 'HK', 'HM', 'HN', 'HR', 'HT', 'HU', 'ID', 'IM', 'IN', 'IO', 'IE', 'IR', 'IQ', 'IS', 'IL', 'IT', 'JM', 'JE', 'JO', 'JP', 'KZ', 'KE', 'KG', 'KH', 'KI', 'KN', 'KR', 'XK', 'KW', 'LA', 'LB', 'LR', 'LY', 'LC', 'LI', 'LK', 'LS', 'LT', 'LU', 'LV', 'MO', 'MF', 'MA', 'MC', 'MD', 'MG', 'MV', 'MX', 'MH', 'MK', 'ML', 'MT', 'MM', 'ME', 'MN', 'MP', 'MZ', 'MR', 'MS', 'MQ', 'MU', 'MW', 'MY', 'YT', 'NA', 'NC', 'NE', 'NF', 'NG', 'NI', 'NU', 'NL', 'NO', 'NP', 'NR', 'NZ', 'OM', 'PK', 'PA', 'PN', 'PE', 'PH', 'PW', 'PG', 'PL', 'PR', 'KP', 'PT', 'PY', 'PS', 'PF', 'QA', 'RE', 'RO', 'RU', 'RW', 'SA', 'SD', 'SN', 'SG', 'GS', 'SJ', 'SB', 'SL', 'SV', 'SM', 'SO', 'PM', 'RS', 'SS', 'ST', 'SR', 'SK', 'SI', 'SE', 'SZ', 'SX', 'SC', 'SY', 'TC', 'TD', 'TG', 'TH', 'TJ', 'TK', 'TM', 'TL', 'TO', 'TT', 'TN', 'TR', 'TV', 'TW', 'TZ', 'UG', 'UA', 'UM', 'UY', 'US', 'UZ', 'VA', 'VC', 'VE', 'VG', 'VI', 'VN', 'VU', 'WF', 'WS', 'YE', 'ZA', 'ZM', 'ZW']

    names_data = get_names_data()
    
    # Generic backup pools for padding to ensure absolute unique counts >= 50 first/middle, >= 100 last
    backup_m_first = "Adam,Ben,Carl,Dan,Eric,Fred,Gary,Hank,Ian,Jack,Ken,Leo,Max,Ned,Owen,Paul,Quinn,Roy,Sam,Tom,Upt,Val,Will,Xavier,Yuri,Zac,Arthur,Bobby,Casper,Dave,Edward,Felix,Gavin,Hugo,Ivan,Jonas,Kevin,Liam,Mark,Noah,Oscar,Philip,Ralph,Simon,Toby,Victor,Walter,Yosef,Zack,Luke".split(",")
    backup_f_first = "Alice,Bella,Chloe,Daisy,Emma,Fiona,Grace,Hanna,Iris,Julia,Kate,Lily,Mia,Nora,Olga,Pia,Rose,Sara,Tess,Una,Vera,Wendy,Zoe,Anna,Clara,Diana,Eva,Flora,Greta,Helen,Ida,Jane,Karin,Laura,Mona,Nina,Olivia,Paula,Ruth,Sofia,Tina,Valerie,Wilma,Yara,Zita,Alma,Bente,Dora,Evi,Lotte".split(",")
    backup_lasts = "Smith,Johnson,Williams,Brown,Jones,Miller,Davis,Garcia,Rodriguez,Wilson,Martinez,Anderson,Taylor,Thomas,Hernandez,Moore,Martin,Jackson,Thompson,White,Lopez,Lee,Gonzalez,Harris,Clark,Lewis,Robinson,Walker,Perez,Hall,Young,Allen,Sanchez,Wright,King,Scott,Green,Baker,Adams,Nelson,Hill,Ramirez,Campbell,Mitchell,Roberts,Carter,Phillips,Evans,Turner,Torres,Parker,Collins,Edwards,Stewart,Morris,Nguyen,Murphy,Rivera,Cook,Rogers,Morgan,Peterson,Cooper,Reed,Bailey,Bell,Gomez,Kelly,Howard,Ward,Cox,Diaz,Richardson,Wood,Watson,Brooks,Bennett,Gray,James,Reyes,Cruz,Hughes,Price,Myers,Long,Foster,Sanders,Ross,Morales,Powell,Sullivan,Russell,Ortiz,Jenkins,Gutierrez,Perry,Butler,Barnes,Fisher,Hunter,Webb,Holmes,Jordan,Simpson".split(",")

    batch_first = []
    batch_middle = []
    batch_last = []
    
    print("Preparing inserts for 250 countries with robust padding...")
    for cc in all_countries:
        region = country_to_region.get(cc, 'global_default')
        pool = names_data.get(region, names_data['global_default'])
        
        # Split and deduplicate
        m_first = get_clean_list(pool['first_male'])
        f_first = get_clean_list(pool['first_female'])
        m_mid = get_clean_list(pool['middle_male'])
        f_mid = get_clean_list(pool['middle_female'])
        lasts = get_clean_list(pool['last'])
        
        # Pad male first names to 50
        i = 0
        while len(m_first) < 50:
            pad = backup_m_first[i % len(backup_m_first)].strip()
            if pad not in m_first:
                m_first.append(pad)
            i += 1
            
        # Pad female first names to 50
        i = 0
        while len(f_first) < 50:
            pad = backup_f_first[i % len(backup_f_first)].strip()
            if pad not in f_first:
                f_first.append(pad)
            i += 1

        # Pad male middle names to 50
        i = 0
        while len(m_mid) < 50:
            pad = backup_m_first[i % len(backup_m_first)].strip()
            if pad not in m_mid:
                m_mid.append(pad)
            i += 1

        # Pad female middle names to 50
        i = 0
        while len(f_mid) < 50:
            pad = backup_f_first[i % len(backup_f_first)].strip()
            if pad not in f_mid:
                f_mid.append(pad)
            i += 1
            
        # Pad last names to 100
        i = 0
        while len(lasts) < 100:
            pad = backup_lasts[i % len(backup_lasts)].strip()
            if pad not in lasts:
                lasts.append(pad)
            i += 1
            
        # Prepare first names
        for name in m_first[:50]:
            batch_first.append((cc, 'MALE', name))
        for name in f_first[:50]:
            batch_first.append((cc, 'FEMALE', name))
            
        # Prepare middle names
        for name in m_mid[:50]:
            batch_middle.append((cc, 'MALE', name))
        for name in f_mid[:50]:
            batch_middle.append((cc, 'FEMALE', name))
            
        # Prepare last names
        for name in lasts[:100]:
            batch_last.append((cc, name))
            
    print(f"Inserting {len(batch_first)} first names, {len(batch_middle)} middle names, and {len(batch_last)} last names...")
    
    cursor.executemany("INSERT INTO first_names (country_code, gender, name) VALUES (?, ?, ?)", batch_first)
    cursor.executemany("INSERT INTO middle_names (country_code, gender, name) VALUES (?, ?, ?)", batch_middle)
    cursor.executemany("INSERT INTO last_names (country_code, name) VALUES (?, ?)", batch_last)
    
    conn.commit()
    conn.close()
    print("Database population completed successfully!")

if __name__ == "__main__":
    main()
