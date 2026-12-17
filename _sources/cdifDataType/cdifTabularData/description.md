# Tabular data description

Describes a delimited or fixed-width tabular text file. Typed as `cdi:TabularTextDataSet` together with at least one other type. The layout properties (delimiter, header, quoting and so on) and the rule that a file is either delimited or fixed-width are those of cdifTabularTextDataSet, which this block composes. This block adds the required `cdif:hasPhysicalMapping`, linking each variable to its column, and the row and column counts as `schema:additionalProperty` items. cdifManifest uses it to describe a tabular file inside an archive.
