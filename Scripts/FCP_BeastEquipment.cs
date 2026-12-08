using System;
using System.Collections.Generic;
using System.Linq;
using DBDef;
using Thea2.Common;
using Thea2.Server;

namespace GameScript
{
    public class FCP_BeastEquipment : ScriptBase
    {
        private static readonly string[] Species = { "GRIFFIN", "KIRIN", "PHOENIX", "UNICORN", "BASILISK", "WOLF" };

        private static IEnumerable<Character> ArmedBeasts(AdventureEventData data)
        {
            var group = data.GetMainPlayerGroup();
            if (group == null || group.abstractGroup || group.ownerID != data.GetMainPlayerID())
                yield break;
            foreach (var reference in group.characters)
            {
                var character = reference.Get();
                if (character == null)
                    continue;
                var id = character.subrace.Get().dbName;
                if (Species.Any(species => id == "SUBRACE-FCP_" + species ||
                    id == "SUBRACE-FCP_CHILD_" + species || id == "SUBRACE-FCP_YOUNG_" + species)
                    && (character.GetEquipment(EInventorySlot.RightHand) != null ||
                        character.GetEquipment(EInventorySlot.LeftHand) != null))
                    yield return character;
            }
        }

        [ScriptAttribute(null)]
        public static bool FRA_FCP_ArmedBeasts(AdventureEventData data, LogicResultAction action, AdvNode node)
        {
            return ArmedBeasts(data).Any();
        }

        [ScriptAttribute(null)]
        public static void FMO_FCP_ReturnBeastWeapons(NOAdventureStatus status, AdventureEventData data, LogicModifier modifier, AdvNode node)
        {
            foreach (var beast in ArmedBeasts(data).ToList())
            {
                var right = beast.GetEquipment(EInventorySlot.RightHand);
                if (right != null)
                    beast.UnEquip(right, true);
                var left = beast.GetEquipment(EInventorySlot.LeftHand);
                if (left != null)
                    beast.UnEquip(left, true);
            }
        }
    }
}
