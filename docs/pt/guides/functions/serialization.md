# Guardar e carregar evidência

[`dstz.serialization` API](../../api/serialization.md)

## Guardar uma distribuição vazia como texto legível {#usage-dstz.serialization.dumps}

[`dumps` · Ver princípio e parâmetros](../../api/serialization.md#dstz.serialization.dumps)

Quando ainda não chegou nenhuma observação, pode guardar uma distribuição vazia e continuar a acrescentar registos depois de a voltar a ler. No exemplo, a versão é 1 e a matriz de registos está vazia, o que indica que não se escreveu nenhum elemento focal. Ao guardar num ficheiro, escreva a cadeia devolvida em UTF-8.

```pycon
>>> from dstz.core.distribution import Evidence
>>> from dstz.serialization import dumps
>>> dumps(Evidence())
'{"version":1,"records":[]}'

```

## Ler evidência externa e verificar um peso individual {#usage-dstz.serialization.loads}

[`loads` · Ver princípio e parâmetros](../../api/serialization.md#dstz.serialization.loads)

Depois de receber um ficheiro de evidência, leia primeiro todo o ficheiro em UTF-8 e passe depois o texto ao analisador. No exemplo consulta-se a etiqueta de texto 甲 e obtém-se 0.5, o que mostra que o peso original foi conservado. Para a usar como atribuição completa de probabilidade, verifique também a outra metade da massa que falta.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.serialization import loads
>>> loads('{"version":1,"records":[["甲",0.5]]}')[Element('甲')]
0.5

```

## Implementação interna

Estas funções auxiliares são disponibilizadas para leitura do código-fonte e depuração.

### Restaurar etiquetas compostas utilizáveis como chaves de dicionário {#usage-dstz.serialization._label}

[`_label` · Ver princípio e parâmetros](../../api/serialization.md#dstz.serialization._label)

Ao ler do JSON uma etiqueta formada por uma região e um número, ative a descodificação para aceitar matrizes. O exemplo conserva a ordem de 甲 e do número 2, e o tuplo obtido pode entrar diretamente num conjunto. Na direção inversa de escrita, passe um tuplo e mantenha as opções por omissão.

```pycon
>>> from dstz.serialization import _label
>>> _label(['甲', 2], decoding=True)
('甲', 2)

```

### Inspecionar a representação dos elementos focais sem ordem antes de escrever {#usage-dstz.serialization._encode}

[`_encode` · Ver princípio e parâmetros](../../api/serialization.md#dstz.serialization._encode)

Ao comparar dois registos exportados, veja primeiro como os conjuntos se convertem em objetos com marcas de tipo. No exemplo, os dois números de entrada aparecem no campo `set`, ordenados como 1, 2 pelo texto codificado. A ordenação textual de números com vários dígitos pode diferir da ordenação numérica.

```pycon
>>> from dstz.serialization import _encode
>>> _encode({2, 1})
{'set': [1, 2]}

```

### Detetar nomes de campos repetidos durante a análise {#usage-dstz.serialization._object}

[`_object` · Ver princípio e parâmetros](../../api/serialization.md#dstz.serialization._object)

Ao inspecionar JSON externo, faça primeiro com que o analisador conserve os pares originais, para que um valor posterior não substitua um campo repetido. No exemplo, o campo da versão aparece só uma vez, pelo que se pode restaurar como dicionário. Se aparecer repetido, levanta-se erro mesmo que as duas entradas contenham 1.

```pycon
>>> from dstz.serialization import _object
>>> _object([('version', 1)])
{'version': 1}

```

### Restaurar matrizes aninhadas como membros de conjuntos {#usage-dstz.serialization._members}

[`_members` · Ver princípio e parâmetros](../../api/serialization.md#dstz.serialization._members)

Ao ler etiquetas de espaços produto, a matriz exterior lista os membros e cada matriz interior representa uma etiqueta composta. O exemplo restaura apenas um tuplo formado por 1 e 2. Para representar dois átomos independentes, coloque-os lado a lado na matriz exterior.

```pycon
>>> from dstz.serialization import _members
>>> _members([[1, 2]])
{(1, 2)}

```
