from pyrogram import raw


def test_namespaced_base_type_with_plain_constructor():
    # walletStakingInfo and walletStakingPrepared are plain constructors that
    # return the namespaced base types wallet.StakingInfo and
    # wallet.StakingPrepared. The generated base package used to import them
    # from the top level, where no such modules exist, so importing pyrogram
    # failed outright after generating the API.
    assert raw.base.wallet.StakingInfo is not None
    assert raw.base.wallet.StakingPrepared is not None
