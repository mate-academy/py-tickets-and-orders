## Relações
MovieSession - 1 to 1 - CinemaHall 
MovieSession - 1 to 1 - Movie


1 to 1 => ForeignKey

ForeignKey:
Parâmetro on_delete=models.CASCADE garante que, quando um filme ou cinema for excluído, todas as sessões relacionadas também sejam automaticamente removidas