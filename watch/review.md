# ZReaL official-pair review

## 12月25日　ZIGNALX 発行確認・監視終了

[公式発表](https://x.com/ZReaL_OFFICIAL/status/2136105310838194679) と [Z李の投稿](https://x.com/ShinjukuSokai/status/2136128829823553887) の本文を公開ミラー2系統で照合。両方に同じCAが記載され、公式発表で最初の公式ペアと明示された。X直接取得は未確認。

- ZIGNALX CA `Ek8QmaxXJpYZjYjjpjtbxViijHm4d9zdpHoCyMjypump`
- [12月24日 23時15分29秒 JST の発行取引](https://solscan.io/tx/3SsPYJj9Tu6ovwVtSfZwengLcJZhcuVX8Wum626Ng45VwR4Amy2PkJc9SvLCRW8U1cCUNSm9ceSn1pbP1f17UjTa) で指定creator、user、手数料支払者、署名鍵が一致。発行鍵は `HrTp5UBJgyvchgpTLJfrPUfm58jNY9aBMFPQEeyVcn1b`。相手通貨はZReaL。
- CAと発行鍵の確信度は高い。鍵を操作した個人や資金の最終的な出所は未確定。以下は監視終了前の記録で、未処理取引を含むため全件の集計ではない。

## 2026-12-24 22:07 JST

判定は**未確定**。公式が正確なCAを本文で公開しておらず、オンチェーン側の発行者・devを公式主体と独立確認できない。

- 公式予告: https://x.com/ZReaL_OFFICIAL/status/2136075736436109659 （投稿IDからの時刻は2026-12-24 21:25:16 JST）
- 現時点の最重要候補: ZENITH
- mint: `BWzwDNhJWbNSpAV5q2gFYbSZTHJTCMgZ1cvdVWLppump`
- 発行署名: `3KjMVCJZcsmu2851oxe8xuD8gcGLauvANYGYRj2TZ2e5zTXBTgdwbZrDAEeeg8p58KQEjKq3zsw2fat4Dk4cEV6a`
- 発行時の手数料負担者・user・指定creator: `61aZGLEfZJZYPKQhzmfze7cHd3p9F6JXWVBzqGcAR9AM`（この発行では同一）
- 画像・名称の一致度は高いが、画像は再利用可能。元ZReaLのcreator `53q5wUjLGFBvBd4EzNSQdR5q3MuMaCaob2RWgoyC8WM4`、主要保有先 `7PwmbVPrjXKnZVBLGJDnQqScDCvm4teJc9MtUNj7m1mY` との直接経路は未確認。
- ZENITH発行者は初回取得213,545,510.450703枚を5分33秒後に全数売却。公式認定を弱める補助事情だが、それ単独で偽物とは断定しない。
- 元の主要保有先から元creatorへ0.5 SOL送金（署名 `5FcS8HDRiQ3k7DPdbJTv7CaU58MhRQmVCwJUgLf31WNmjVFjSTd9wPNvYNXLevZsEvLUvBibEtJfX9NbyHyRrcga`）、直後に元creatorが作成者手数料を5.412666718 SOL回収（署名 `4FvyXwGwj77KJ66aoET8K6wdK3xYdSxDqXjTnEUGRVRJRBh9kxqMKLy5g2Lot8ch5ZzTxpDjcNPiv2HuErUEpJ96`）。ただしZENITH資金経路との接点なし。

確信度: オンチェーン事実 **高** / ZENITHが公式ペアである判断 **低〜中** / 最終確定 **不可**。

## 12月24日 22:12 JST　同名ミントの区別と14日分の補足

- 22:03:20、先のZENITHと同じ鍵 [61aZGLEf…AR9AM](https://solscan.io/account/61aZGLEfZJZYPKQhzmfze7cHd3p9F6JXWVBzqGcAR9AM) が、新たなZPULSEを作成。CAは 8JuhBKZesg7R8ESVz55ydfUVcdTfuedZt6G5SWpLpump。[署名](https://solscan.io/tx/EjwUUsVSiR96TyAN1rej5QN6yoTYy8H3QDcJWHqRPfFnVViFFqdPLRo1CzmefxUCBjGhaGnB6JhJvapjcTorvcS)。Pumpのcreator・手数料負担者・署名者が一致し、相手通貨は元のZReaL。21:24:58発行の6SvpfbnW…とは別のミント。
- 22:06:05に同じ署名者が初回取得量と同じ213,478,505.452015枚を売却。[署名](https://solscan.io/tx/4nUkX5XxcixqxUspgX9fXEmm6wFDnq52hK7sTF9ktuSeSgRNt9F9BYpeTVRkbVsxPcRPjR4hP46KzwB3zioF5YHC)。ネイティブSOL純増は8.419846501。これら2件で同じ鍵が関与した確信度は高い。ZReaL公式による発行とは確認できない。
- 主要保有先7PwmbVPr…には、12月12日 [署名](https://solscan.io/tx/3nwAkQzCjUji29iTM2ku72qxxMCtMJbbgQPWtcNCJiNhSKm3JgnjREk5ytTyjdiwfQxD28F3FA4ZLgZ1wVFnXbED) と21日 [署名](https://solscan.io/tx/5mTbrVpUXkLQAbYZzpnARv8Xzuwm16goS6tzf5TNn9AXKoEeavqLhfhdarTBriMriQZdi1LqqtcqQsV8ye5XBvH) に計465,244.124343 nSAIが着金。受領先はどちらにも署名していない。21日の取引ではZignal・旧ZPULSEの入金経路と共通する署名者2件が出現するが、共通の交換経路でも説明できる。送金サービスの利用者が同じとは判定しない。
- 12月16日に53q5wUjL…からD9yHVy87…へ出た644.442644 USDCが2秒後に同額で7uTT8Xi5…へ移った。複数の入金が混ざるためそこで個別の帰属を保留。[署名と経路](../2026-12-24/hub.csv)
- [継続監視の明細](activity.csv) のdepthは、0が元の2件、1–4は下流の観測、−1は周辺の監視先。−1は資金経路が確定したことを意味しない。周辺では旧調査のアドレスと関連トークン口座から、22時以後に検出した取引を収録。

## 12月24日 22時以降の発行署名と入金元

公開取引から確認した経路。公式性・運営者の身元は未確認。発行イベントのuserと支払人のうち署名した鍵から、発行前14日内の各段階で最初に検出した0.01 SOL以上の送金者署名付き入金を最大4層確認。期間内の取得件数が10件以上の口座では遡及を停止。資金の同一性は保証しない。

- 22:15:26 [BvhnHGza…1pump](https://solscan.io/tx/31CuTj4aqXCyvg9762TzWvzZXFeDTpfYbbuUx5Q729JVEfPGG21n2s76Fe1s4o5jTWDKAY3MPw81GcfpyfmYBRYd)　user HAYowm66…4tW5Y　指定creator署名なし
  - 2026-12-24T22:12:02 [Ef3on2hQ…YEuGN → HAYowm66…4tW5Y 0.55371 SOL](https://solscan.io/tx/5VzxB5d8ssci4ZS4r9i7YMBh1kQHrUfJjR7kz5JstuC9cyZEUHQKjE92e3aCW1goyQ6unECKeLT4oZbargVujXdH)
- 22:14:13 [ACPKUwih…upump](https://solscan.io/tx/39VsKq7VeipMz8wzABXAsYGXfU2jqYVdm2vuwRmcFRtCa9ZzG3f1qBLtLA3fFWTCQHVko4tNZfJMY8Ufx1qJaixW)　user E2EL8wUk…KE7p1　指定creator署名あり
  - 2026-12-24T22:14:00 [GZ5P2XYy…uKDUG → E2EL8wUk…KE7p1 2.163499975 SOL](https://solscan.io/tx/3ReLH6a3viSFCDR1FeTMH5TfNgHTCdCWmSfaXnBHS8jsJk98yK2iHCjRroS8n3FXxbuZ9URMVid4Su8zsWuNvs8F)
- 22:01:29 [EbfHbXjp…9pump](https://solscan.io/tx/435TUnQ2dEHy6asDamF8yCUX2uMq31xnrM44ZPGKxJQ3LFHz3kntExmzw4t7hQBtaAbPSaMByUxJp3UGEHva5PH3)　user 6tKhG9gp…fThLx　指定creator署名あり
  - 2026-12-24T21:17:52 [4KdsvcEJ…mSJY3 → 6tKhG9gp…fThLx 1.901155578 SOL](https://solscan.io/tx/2R9byq8EfYTsU7vwHjPRb1NP8yntbEeLsfofHSNgeJYnJt4M7abReNF8LNTLeNQwyiCzJce34N1yA2FmGVZWnRnS)
- 22:02:58 [CEPSRNeU…Kpump](https://solscan.io/tx/3WzFu6c49cccMzDo7yXqJAPuTKMygQBahA6yJZWzNFk5wnDTmZaj7cQFHvH3qxqLNPUVWBQxgYqrb1ERMxU4Hmej)　user 4yFCNBVN…wvwym　指定creator署名あり
  - 2026-12-24T22:00:31 [A77HErqt…Z4RiR → 4yFCNBVN…wvwym 2.981604 SOL](https://solscan.io/tx/2zQqLKzMNnQJ7fLn5cdDPzA4KekMyP8C2v4fWZ4UASmWnsKR5kbxh8MjvxSEDZh6KitKwgmjFLapo57UyAQkfHaJ)
- 22:03:20 [8JuhBKZe…Lpump](https://solscan.io/tx/EjwUUsVSiR96TyAN1rej5QN6yoTYy8H3QDcJWHqRPfFnVViFFqdPLRo1CzmefxUCBjGhaGnB6JhJvapjcTorvcS)　user 61aZGLEf…AR9AM　指定creator署名あり
  - 2026-12-24T21:45:00 [CBHACgVj…e2b4x → 61aZGLEf…AR9AM 26.993859967 SOL](https://solscan.io/tx/4GRp5r6Vk8yNEyLcat2rJroQBrXsNcV4pburjiMr4hW6t4LUhQiCCgrU5Rdarzozeev9uhhMUCvf2wendx9uGbuV)
  - 2026-12-24T20:16:27 [DhVJZE7z…59qCF → CBHACgVj…e2b4x 4.664603661 SOL](https://solscan.io/tx/3RT3JxLbws7pudgWuhT1dvetU7TeqKFmwGU82koAx6ZJPkCUkcPVUFCDo4an8UvsCZtkNRKR5pPUzKbJ6ZDsZBxD)
  - 2026-12-24T20:15:58 [HUsNgtud…6njLS → DhVJZE7z…59qCF 4.664683661 SOL](https://solscan.io/tx/2iEUsfQzeRiKfwptkDDGZjHmX8b9cRNpYFdCvcnY9pcqL425YXdGVwW941qaawxfEtFhLjSCL4TsKxNx8S8aMFpW)
  - 2026-12-24T20:14:38 [HBQ2TC2g…bVoWB → HUsNgtud…6njLS 0.05 SOL](https://solscan.io/tx/48YSMbhnJsEjDaYQqyhpPJYGbnDqf6AxmoaHGaf9PjNxF1u2eGjPvdsV17fsvBf2S6nAek9t2kaiai6bNpwen8HF)


## 12月24日 23:05 JST　旧creatorの追加活動と反復発行

公式2アカウントの公開投稿について、正確なCAを本文で示す新規告知は確認できない。したがって最終認定は保留。

- 22:44:24、旧ZReaL creator `53q5wUjLGFBvBd4EzNSQdR5q3MuMaCaob2RWgoyC8WM4` が署名した取引で **+2.222145291 SOL**。[署名](https://solscan.io/tx/4SRsLkxF913Y2bAGYFTmpYKGgJVGEhVQiCEziaeDqrZZLFua4mCpBwxtY3NV6TVkRu8HqspByu43FoPZnKYTo5Z)
- 22:52:59、同じ旧creatorが署名した取引で **−0.777024 SOL / +19,589.818142 ZReaL**。元ZReaLのプール `imG3UwuWh2YQPgu6TjV7UHAqtSEMDyWQ7ux8zqUG3JH` から同アドレスへのZReaL移動を確認。SOLは3先へ0.0034965、0.00001、0.7735035。複合取引のため単純送金と断定しない。[署名](https://solscan.io/tx/2ZrWssMNon4PQGzyYB5Z3K68Zd4rBFKNSVE4oCTFKvNmzdfLYPZoharczBTqK1G9NSFT1rtKUnrK4bMkpXFv2tap)
- 23:01:57、旧creatorが署名した取引で **+2.564417527 SOL**。[署名](https://solscan.io/tx/3TdpBV9tSt7M2f8nhcNYi7TmoL81Et8aQBf4KXWqUjupfCVymsbA3tTN67KS8V69DNktehq7CbZJgZGEv6FgizCk)
- 上記2件のSOL増加は旧creator自身の署名を伴うが、収録CSVだけでは命令種別を独立分類していない。ペアトークン発行資金との接続も未確認。
- 22:59:11、ZENITH・ZPULSEと同じ `61aZGLEfZJZYPKQhzmfze7cHd3p9F6JXWVBzqGcAR9AM` が別ミント `BQAtN7c4Zy7SAzyQghnHyo6BU3SkWdFczVXAJA77pump` を発行。[署名](https://solscan.io/tx/2W1rw4x7BoL5hUiehisn1HwbDkGvybZ4H4mNnZmhfWxhnn1EoybWPoEHPBQYREckMartrHpbJv4Gyvoei3ocmM7G)。この取引では指定creator・user・署名鍵が一致する。反復発行のため、画像や名称だけで同鍵を公式devと認定できない。

確信度: 上記オンチェーン増減・発行関与 **高** / 旧creatorと新規候補devの接続 **未確認** / 公式CA **未確定**。


## 12月25日 00:05 JST　公式URL付き候補と重点先の大口移動

**最終判定は未確定**。監視記録にZReaL公式アカウントの投稿URLを伴う発行候補が初めて現れたが、監視条件自身が「告知候補のURLは公式認定を意味しない」としており、投稿本文での正確なCA表示をこの確認経路から独立取得できていない。また、発行鍵を公式devへ結び付ける別根拠も未確認。

- 公式URL付き候補CA: `Ek8QmaxXJpYZjYjjpjtbxViijHm4d9zdpHoCyMjypump`
- 発行署名: [3SsPYJj9…f17UjTa](https://solscan.io/tx/3SsPYJj9Tu6ovwVtSfZwengLcJZhcuVX8Wum626Ng45VwR4Amy2PkJc9SvLCRW8U1cCUNSm9ceSn1pbP1f17UjTa)
- 公式投稿候補: https://x.com/ZReaL_OFFICIAL/status/2136105310838194679
- 発行時のfee payer・user・指定creator・署名鍵: `HrTp5UBJgyvchgpTLJfrPUfm58jNY9aBMFPQEeyVcn1b`（この発行では同一）
- 指定creatorは元ZReaL creator `53q5wUjLGFBvBd4EzNSQdR5q3MuMaCaob2RWgoyC8WM4` と異なる。既知の旧候補creator一覧との一致も未確認。
- 23:17:56、元ZReaL creatorが署名し、合計約9.919782238 SOLを3先へ移動。[署名](https://solscan.io/tx/Cjh5u8BKgz9GLLofS5dA1mu198WyLjN1xjiVjuYYZaEB4L6XN5T1KLdTXWF4VHcaGPe2t7CD4F8ZgQmd1RzxZ7C)
- 23:19:24、主要保有先 `7PwmbVPrjXKnZVBLGJDnQqScDCvm4teJc9MtUNj7m1mY` が署名し、合計約5.646269143 SOLを3先へ移動。[署名](https://solscan.io/tx/5QYxHZFNCf418x8FtLNtkJqcb4sMpK1tAbdVZu6sL4WQudXZCGSreyWpdEvxPRFnQbGyjQt1yaVKj83FhjfXhAQg)
- 監視は追跡件数上限に達し、一部履歴が未収録。このため下流4層の完全性は保証できない。

確信度: 発行署名・発行時の鍵一致 **高** / 公式投稿URLとの自動紐づけ **中〜高** / 投稿本文による正確なCA明示 **未独立確認** / `HrTp5UBJ…` が公式devである判断 **未確認** / 最終確定 **不可**。


## 12月25日 01:05 JST　2件目の公式URLとオンチェーン独立照合

**確定は保留**。前回候補と同一CAに `@ShinjukuSokai` の新規投稿URLも追加された。第三者オンチェーン記録でも名称・CA・creator・発行署名は一致する。ただし、公式2投稿の本文を独立取得できず、正確なCAが公式本文に明記されたことまでは確認できない。

- 候補名: ZIGNALX
- CA: `Ek8QmaxXJpYZjYjjpjtbxViijHm4d9zdpHoCyMjypump`
- 発行署名: [3SsPYJj9…f17UjTa](https://solscan.io/tx/3SsPYJj9Tu6ovwVtSfZwengLcJZhcuVX8Wum626Ng45VwR4Amy2PkJc9SvLCRW8U1cCUNSm9ceSn1pbP1f17UjTa)
- 指定creator・fee payer・発行署名者: `HrTp5UBJgyvchgpTLJfrPUfm58jNY9aBMFPQEeyVcn1b`（同一）
- 元ZReaL creator `53q5wUjLGFBvBd4EzNSQdR5q3MuMaCaob2RWgoyC8WM4` とは異なる。
- 公式投稿候補1: https://x.com/ZReaL_OFFICIAL/status/2136105310838194679
- 公式投稿候補2: https://x.com/ShinjukuSokai/status/2136128829823553887
- 第三者記録は作成時刻2026-12-24 23:15:29 JST、creator、発行署名、84秒後のPumpSwap移行を独立一致させている。
- トークンmetadata内のXリンクは `ZReaL0OFFICIAL`（数字0を含む別表記）であり、公式性の補強には用いない。

重点先の追加活動:

- 23:47:45、主要保有先が署名し500万枚の別トークンを移動。[署名](https://solscan.io/tx/4o7bn14D3Aqch9EK6mFYqChFDq2YsEZNLWfEqbTEM2KVcDyCsZLxxu1gLga68AW3tdiLRipXsn52Cjy2PWy1Hzw2)
- 23:48:06、主要保有先から元creatorへ0.203905598 SOL。[署名](https://solscan.io/tx/5unFpDHXMMS6qV8mnf1sbinNY27KSR2NLVJRyYiWp7DaAQKTDwRCF98vfAx5YCDHYSmwSB62aDPEgYBPpKCgiNBV)
- 23:48:16、元creatorが署名した取引でSOL純増 +24.740734661。[署名](https://solscan.io/tx/2boUvLCurbQAWUDHaaCfD38rEcnPYybrUcPaXLK4pVuW4ftQyheJsZBj6PGx2JCkxuraKu6rwPnWz51sXpDXHMtJ)

監視異常: Windows実行環境への接続に失敗し、ローカル3フォルダと `verified.json` の確認・更新はこの回では実行不能。公開Gitの監視記録は2026-12-25 01:05:11 JSTまで更新されているため、公開情報の照合は継続できた。

確信度: CA・creator・発行署名のオンチェーン一致 **高** / 公式2投稿との候補紐づけ **高** / 公式本文による正確なCA明示 **未独立確認** / creatorが公式devである最終認定 **中〜高だが未確定** / 最終確定 **保留**。


## 12月25日 02:05 JST　重点2アドレスの連続大口移動

**公式CA・devの最終判定は引き続き保留**。公式投稿本文の取得を再試行したがX側がHTTP 403を返し、正確なCAの本文明示を独立確認できなかった。候補CA、発行署名、指定creatorに変更はない。

- 01:39:00、元creatorが署名した取引でSOL純増 **+3.311152703**。[署名](https://solscan.io/tx/wmaT1VVb6vxgovGFVYfX5ceGfcuA91Fz6DuKUFsSRn169b4rv9JWwLcTSZLvC18u7eCJAQ5sFaH7BvmQqmc4bxZ)
- 01:41:02、元creator `53q5wUjLGFBvBd4EzNSQdR5q3MuMaCaob2RWgoyC8WM4` から主要保有先 `7PwmbVPrjXKnZVBLGJDnQqScDCvm4teJc9MtUNj7m1mY` へ **27.5 SOL**。[署名](https://solscan.io/tx/2cRa9uHtQ6PUCutgNTxhGTiEXJDGSpm3eMNY3bHSH3aQQ7sWzzuSCP5Ki3Uk9kHQZMmXPf6VoLRr5MHkgYMWwT75)
- 01:41:32、主要保有先が署名し、合計 **27.481 SOL**を3先へ移動。[署名](https://solscan.io/tx/3fG47LmNgqsWRFzunEftHMkzzKoKRmqLWK6AjPhK2qY7jHr1FNnLAkqqFHPYKuPHTCdRUTzr4TpM7wyhUZEZVMKe)
- 01:43:47、主要保有先から `D9yHVy87…dcybB` へ **1,686.363812 USDC**。[署名](https://solscan.io/tx/2HBHEJBhMens2dEg97YFKCTWxMAkyfXki8dNJEARV9xYRZT6duu7e1GgTENMrESaGE8GmrwackN6g7iupi9qkWLn)
- `D9yHVy87…dcybB` は12月16日に元creatorから644.442644 USDCを受けた既観測先。ただし今回のUSDC移動と公式ペア発行資金の接続は未確認。

監視異常: 実行環境は復旧したが、指定されたWindows作業フォルダは現在のワークスペース内に存在せず、ローカル監視状態を直接確認できない。公開監視記録は02:05:06 JSTまで更新済み。追跡件数上限による一部履歴未収録も継続。

確信度: 上記送金 **高** / 公式候補CA・発行署名のオンチェーン一致 **高** / 公式本文での正確なCA明示 **未独立確認** / 最終確定 **保留**。


## 12月25日 06:05 JST　元creatorの追加SOL増加

- 05:44:04、元ZReaL creator `53q5wUjLGFBvBd4EzNSQdR5q3MuMaCaob2RWgoyC8WM4` が署名した取引でSOL純増 **+2.337684214**。[署名](https://solscan.io/tx/4st7fMaVfjXdhzSfBUK2N7pzApbuwts5dh44Eh5Mvd97DjJqTcDRKFHi4E2uh8zVUoC73i4hksS68aGBqxemTzQe)
- 収録データだけでは命令種別を独立分類していない。候補ZIGNALXの発行鍵 `HrTp5UBJ…Vcn1b` または公式ペア発行資金との接続は未確認。
- 公式2投稿本文での正確なCA明示は今回も独立確認できず、候補CA・発行署名・指定creatorに変更なし。

確信度: SOL純増と元creator署名 **高** / 公式候補との関連 **未確認** / 最終確定 **保留**。
