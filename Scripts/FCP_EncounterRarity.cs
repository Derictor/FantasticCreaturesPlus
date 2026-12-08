using Thea2.Common;
using Thea2.Server;
using UnityEngine;

namespace GameScript
{
    public class FCP_EncounterRarity : ScriptBase
    {
        // Only affects encounter events, not training, crafting or growth.
        // Unity RNG is evaluated whenever an encounter eligibility is tested.
        [ScriptAttribute(null)]
        public static bool FRA_FCP_RareAdult(AdventureEventData data, LogicResultAction action, AdvNode node)
        { return Random.Range(0, 100) < 10; }

        [ScriptAttribute(null)]
        public static bool FRA_FCP_RareJuvenile(AdventureEventData data, LogicResultAction action, AdvNode node)
        { return Random.Range(0, 100) < 17; }
    }
}
