# Serenda Tools: free web calculators

Small utilities for freelancers, merchants and everyday planning. This repository contains original, standalone Python examples for five common calculations. It does not contain the production website or its checkout code. Web calculators are free to use; some pages offer optional paid workbooks. The MIT license applies to the repository code and documentation, not those workbooks.

**Telegram:** [@FerramentasSerendaBot](https://t.me/FerramentasSerendaBot) · [Ferramentas Serenda (PT-BR)](https://t.me/FerramentasSerenda) · [Serenda Tools (EN)](https://t.me/SerendaTools)

## Run locally

Requires Python 3. No dependencies, credentials or network calls.

```sh
python3 -m unittest -v
```

```python
from formulas import floor_price, weighted_split, hourly_rate, reorder_point, break_even_units

floor_price(70, 10)                  # Decimal('77.78')
weighted_split(500, [1] * 8 + [.5] * 4)  # 50 per adult, 25 per child
hourly_rate(3600, 400, 100)           # Decimal('40.00')
reorder_point(8, 6, 12)              # 60 units
break_even_units(600, 30, 14)         # 38 units
```

The fee example assumes a single percentage applied to the final price. The rate example uses billable hours rather than total hours worked. The stock example uses a user-supplied safety buffer. The break-even example assumes a positive contribution per unit. Any tax, employment or financing tools linked below are estimates, not professional advice.

## Web calculators by language

### Português (Brasil)

- [Calculadora churrasco festa](https://sys.serenda.app.br/n/calculadora-churrasco-festa/)
- [Calculadora cubagem frete peso taxável](https://sys.serenda.app.br/n/calculadora-cubagem-frete-peso-taxavel/)
- [Calculadora décimo terceiro proporcional](https://sys.serenda.app.br/n/calculadora-decimo-terceiro-proporcional/)
- [Calculadora descontos sucessivos](https://sys.serenda.app.br/n/calculadora-descontos-sucessivos/)
- [Calculadora estoque mínimo](https://sys.serenda.app.br/n/calculadora-estoque-minimo/)
- [Calculadora férias proporcionais](https://sys.serenda.app.br/n/calculadora-ferias-proporcionais/)
- [Calculadora horas extras adicional](https://sys.serenda.app.br/n/calculadora-horas-extras-adicional/)
- [Calculadora juros atraso](https://sys.serenda.app.br/n/calculadora-juros-atraso/)
- [Calculadora MEI impostos](https://sys.serenda.app.br/n/calculadora-mei-impostos/)
- [Calculadora ponto equilíbrio unidades](https://sys.serenda.app.br/n/calculadora-ponto-equilibrio-unidades/)
- [Calculadora precificação marketplace](https://sys.serenda.app.br/n/calculadora-precificacao-marketplace/)
- [Calculadora rescisão CLT](https://sys.serenda.app.br/n/calculadora-rescisao-clt/)
- [Calculadora tinta litros demão](https://sys.serenda.app.br/n/calculadora-tinta-litros-demao/)
- [Calculadora valor hora freelancer](https://sys.serenda.app.br/n/calculadora-valor-hora-freelancer/)
- [Churrasco 30 pessoas](https://sys.serenda.app.br/n/churrasco-30-pessoas/)
- [Churrasco poucas pessoas](https://sys.serenda.app.br/n/churrasco-poucas-pessoas/)
- [Comparar ML clássico premium](https://sys.serenda.app.br/n/comparar-ml-classico-premium/)
- [Desconto sem prejuízo](https://sys.serenda.app.br/n/desconto-sem-prejuizo/)
- [Estoque segurança por dias](https://sys.serenda.app.br/n/estoque-seguranca-por-dias/)
- [Gelo para churrasco](https://sys.serenda.app.br/n/gelo-para-churrasco/)
- [Juros boleto por dia](https://sys.serenda.app.br/n/juros-boleto-por-dia/)
- [Multa por atraso simulador](https://sys.serenda.app.br/n/multa-por-atraso-simulador/)
- [Rateio churrasco](https://sys.serenda.app.br/n/rateio-churrasco/)
- [Simulador financiamento SAC vs price](https://sys.serenda.app.br/n/simulador-financiamento-sac-vs-price/)
- [Taxa Shopee](https://sys.serenda.app.br/n/taxa-shopee/)

### English

- [Amazon marketplace fee scenario](https://sys.serenda.app.br/n/amazon-marketplace-fee-scenario/)
- [Break even units](https://sys.serenda.app.br/n/en/break-even-units/)
- [Cookout food estimate](https://sys.serenda.app.br/n/cookout-food-estimate/)
- [eBay seller fee comparison](https://sys.serenda.app.br/n/ebay-seller-fee-comparison/)
- [Etsy fee what if](https://sys.serenda.app.br/n/etsy-fee-what-if/)
- [Event ice supply](https://sys.serenda.app.br/n/event-ice-supply/)
- [Event party budget](https://sys.serenda.app.br/n/en/event-party-budget/)
- [Freelance hourly rate](https://sys.serenda.app.br/n/en/freelance-hourly-rate/)
- [Marketplace profit calculator](https://sys.serenda.app.br/n/en/marketplace-profit-calculator/)
- [Overdue invoice 15 day estimate](https://sys.serenda.app.br/n/overdue-invoice-15-day-estimate/)
- [Small shop reorder point](https://sys.serenda.app.br/n/small-shop-reorder-point/)
- [Stock reorder calculator](https://sys.serenda.app.br/n/en/stock-reorder-calculator/)
- [Supplier delay reorder scenario](https://sys.serenda.app.br/n/supplier-delay-reorder-scenario/)

### Español

- [Barbacoa familiar raciones](https://sys.serenda.app.br/n/barbacoa-familiar-raciones/)
- [Break even units](https://sys.serenda.app.br/n/es/break-even-units/)
- [Comisión Etsy escenario](https://sys.serenda.app.br/n/comision-etsy-escenario/)
- [Comparar comisiones eBay](https://sys.serenda.app.br/n/comparar-comisiones-ebay/)
- [Costos Amazon por venta](https://sys.serenda.app.br/n/costos-amazon-por-venta/)
- [Event party budget](https://sys.serenda.app.br/n/es/event-party-budget/)
- [Freelance hourly rate](https://sys.serenda.app.br/n/es/freelance-hourly-rate/)
- [Hielo fiesta reserva](https://sys.serenda.app.br/n/hielo-fiesta-reserva/)
- [Interés factura vencida](https://sys.serenda.app.br/n/interes-factura-vencida/)
- [Marketplace profit calculator](https://sys.serenda.app.br/n/es/marketplace-profit-calculator/)
- [Punto pedido tienda](https://sys.serenda.app.br/n/punto-pedido-tienda/)
- [Reserva inventario retraso](https://sys.serenda.app.br/n/reserva-inventario-retraso/)
- [Stock reorder calculator](https://sys.serenda.app.br/n/es/stock-reorder-calculator/)

## Other resources

The [Serenda catalog](https://sys.serenda.app.br/ofertas/) also lists trackers, generators, templates and offers. These are separate from the calculator list above.

**Português (Brasil)**

- [Controle estoque simples](https://sys.serenda.app.br/n/controle-estoque-simples/)
- [Gerador contrato serviço](https://sys.serenda.app.br/n/gerador-contrato-servico/)
- [Gerador recibo orçamento](https://sys.serenda.app.br/n/gerador-recibo-orcamento/)
- [Kit 3 planilhas](https://sys.serenda.app.br/n/kit-3-planilhas/)
- [Rascunho declaração conteudo postagem](https://sys.serenda.app.br/n/rascunho-declaracao-conteudo-postagem/)

**English**

- [Invoice quote generator](https://sys.serenda.app.br/n/en/invoice-quote-generator/)
- [Late payment invoice tracker](https://sys.serenda.app.br/n/en/late-payment-invoice-tracker/)
- [Residential lease rental agreement pack](https://sys.serenda.app.br/n/en/residential-lease-rental-agreement-pack/)
- [Service agreement NDA pack](https://sys.serenda.app.br/n/en/service-agreement-nda-pack/)
- [Small business profit tax tracker](https://sys.serenda.app.br/n/en/small-business-profit-tax-tracker/)

**Español**

- [Invoice quote generator](https://sys.serenda.app.br/n/es/invoice-quote-generator/)
- [Late payment invoice tracker](https://sys.serenda.app.br/n/es/late-payment-invoice-tracker/)
- [Residential lease rental agreement pack](https://sys.serenda.app.br/n/es/residential-lease-rental-agreement-pack/)
- [Service agreement NDA pack](https://sys.serenda.app.br/n/es/service-agreement-nda-pack/)
- [Small business profit tax tracker](https://sys.serenda.app.br/n/es/small-business-profit-tax-tracker/)

See [LICENSE](LICENSE) for the files in this repository.
